"""Versao corrigida e segura da autenticacao.

Correcoes principais:
1. Query parametrizada (nunca string formatada/interpolada com entrada do usuario).
2. Senha armazenada com hash derivado de senha (PBKDF2-HMAC-SHA256 + salt por usuario),
   comparado em tempo constante (hmac.compare_digest). Nunca armazenar senha em texto puro.
3. Busca pelo usuario apenas; a senha e verificada em Python (obrigatorio para hash).
4. Erros internos nao vazam detalhes; retorno unico para falha (anti enumeracao).
5. Conexao sempre fechada, mesmo em erro.
"""
import hashlib
import hmac
import os
import sqlite3

DB_PATH = "banco_de_dados_db"
PBKDF2_ITERATIONS = 600_000
_ALGO = "pbkdf2_sha256"
_MAX_USUARIO = 150
_MAX_SENHA = 1024


def hash_senha(senha: str, salt: bytes | None = None) -> str:
    """Gera o hash persistido: pbkdf2_sha256$iteracoes$salt_hex$hash_hex."""
    if salt is None:
        salt = os.urandom(16)
    derivado = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, PBKDF2_ITERATIONS)
    return f"{_ALGO}${PBKDF2_ITERATIONS}${salt.hex()}${derivado.hex()}"


def verificar_senha(senha: str, armazenado: str) -> bool:
    try:
        algoritmo, iteracoes, salt_hex, hash_hex = armazenado.split("$")
    except (ValueError, AttributeError):
        return False
    if algoritmo != _ALGO:
        return False
    try:
        salt = bytes.fromhex(salt_hex)
        esperado = bytes.fromhex(hash_hex)
        n = int(iteracoes)
    except ValueError:
        return False
    if n < 1:
        return False
    derivado = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, n)
    return hmac.compare_digest(derivado, esperado)


_DUMMY_HASH = None


def _hash_dummy() -> str:
    """Hash valido para equalizar o tempo quando o usuario nao existe."""
    global _DUMMY_HASH
    if _DUMMY_HASH is None:
        _DUMMY_HASH = hash_senha("valor-aleatorio-nao-reutilizavel")
    return _DUMMY_HASH


def fazer_login(usuario: str, senha: str):
    """Retorna dict com dados minimos do usuario autenticado, ou None.

    Nao retorna a linha crua (evita vazar hash/colunas nao necessarias).
    """
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return None
    usuario = usuario.strip()
    if not usuario or len(usuario) > _MAX_USUARIO or len(senha) > _MAX_SENHA:
        return None

    conexao = None
    try:
        conexao = sqlite3.connect(DB_PATH)
        conexao.row_factory = sqlite3.Row
        # Parametro = ? : o valor nunca entra no SQL, e tratado como dado.
        linha = conexao.execute(
            "SELECT id, username, password, perfil FROM usuarios WHERE username = ?",
            (usuario,),
        ).fetchone()
    except sqlite3.Error:
        # Em producao: registre o erro com logger/servico de observabilidade,
        # sem devolver detalhes ao usuario.
        return None
    finally:
        if conexao is not None:
            conexao.close()

    if linha is None:
        verificar_senha(senha, _hash_dummy())  # iguala tempo de resposta
        return None

    if not verificar_senha(senha, linha["password"]):
        return None

    return {"id": linha["id"], "username": linha["username"], "perfil": linha["perfil"]}


def cadastrar_usuario(username: str, senha: str) -> None:
    """Exemplo de criacao: a senha e hasheada ANTES de ir para o banco."""
    if not isinstance(username, str) or not isinstance(senha, str):
        raise ValueError("dados invalidos")
    username = username.strip()
    if not username or len(username) > _MAX_USUARIO or len(senha) < 8 or len(senha) > _MAX_SENHA:
        raise ValueError("senha/usuario invalidos")
    conexao = sqlite3.connect(DB_PATH)
    try:
        conexao.execute(
            "INSERT INTO usuarios (username, password, perfil) VALUES (?, ?, ?)",
            (username, hash_senha(senha), "user"),
        )
        conexao.commit()
    finally:
        conexao.close()