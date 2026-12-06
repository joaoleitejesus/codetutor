"""Testes do cliente da nuvem, contra um servidor falso (nenhuma rede real é usada)."""

import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

from codetutor import nuvem


class Servidor(HTTPServer):
    def __init__(self):
        super().__init__(("127.0.0.1", 0), Manipulador)
        self.linhas = []
        self.pedidos = []
        self.status_post = 201


class Manipulador(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        tamanho = int(self.headers["Content-Length"])
        corpo = json.loads(self.rfile.read(tamanho))
        self.server.pedidos.append((self.path, {k.lower(): v for k, v in self.headers.items()}, corpo))
        if self.server.status_post < 300:
            corpo["id"] = len(self.server.linhas) + 1
            self.server.linhas.append(corpo)
        self.send_response(self.server.status_post)
        self.end_headers()

    def do_GET(self):
        consulta = urlparse(self.path)
        filtros = parse_qs(consulta.query)
        linhas = self.server.linhas
        if "participante" in filtros:
            alvo = filtros["participante"][0].removeprefix("eq.")
            linhas = [l for l in linhas if l["participante"] == alvo]
        inicio, fim = self.headers["Range"].split("-")
        pagina = linhas[int(inicio) : int(fim) + 1]
        corpo = json.dumps(pagina).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(corpo)


def registro(participante="P01", exercicio="VAR-001", tentativa=1):
    return {
        "participante": participante,
        "exercicio_id": exercicio,
        "assunto": "variaveis",
        "nivel": 1,
        "tentativa": tentativa,
        "correta": 1,
        "finalizado": 1,
        "data_hora": "2026-11-22T10:00:00+00:00",
    }


class TestNuvem(unittest.TestCase):
    def setUp(self):
        self.servidor = Servidor()
        threading.Thread(target=self.servidor.serve_forever, daemon=True).start()
        self.addCleanup(self.servidor.server_close)
        self.addCleanup(self.servidor.shutdown)
        self.url = f"http://127.0.0.1:{self.servidor.server_address[1]}"

    def test_envia_com_chave_e_corpo_corretos(self):
        self.assertTrue(nuvem.enviar_tentativa(self.url, "segredo", registro()))
        caminho, cabecalhos, corpo = self.servidor.pedidos[0]
        self.assertEqual(caminho, "/rest/v1/tentativas")
        self.assertEqual(cabecalhos["apikey"], "segredo")
        self.assertEqual(cabecalhos["authorization"], "Bearer segredo")
        self.assertEqual(corpo["participante"], "P01")

    def test_erro_do_servidor_devolve_false(self):
        self.servidor.status_post = 401
        self.assertFalse(nuvem.enviar_tentativa(self.url, "errada", registro()))

    def test_sem_rede_devolve_false_e_none(self):
        morto = "http://127.0.0.1:9"
        self.assertFalse(nuvem.enviar_tentativa(morto, "k", registro()))
        self.assertIsNone(nuvem.listar_tentativas(morto, "k"))

    def test_lista_todos_e_filtra_por_participante(self):
        nuvem.enviar_tentativa(self.url, "k", registro("P01"))
        nuvem.enviar_tentativa(self.url, "k", registro("P02"))
        self.assertEqual(len(nuvem.listar_tentativas(self.url, "k")), 2)
        so_p02 = nuvem.listar_tentativas(self.url, "k", "P02")
        self.assertEqual([l["participante"] for l in so_p02], ["P02"])

    def test_pagina_quando_passa_do_limite(self):
        antigo = nuvem.TAMANHO_PAGINA
        nuvem.TAMANHO_PAGINA = 2
        self.addCleanup(setattr, nuvem, "TAMANHO_PAGINA", antigo)
        for i in range(5):
            nuvem.enviar_tentativa(self.url, "k", registro(tentativa=i + 1))
        todas = nuvem.listar_tentativas(self.url, "k")
        self.assertEqual([l["tentativa"] for l in todas], [1, 2, 3, 4, 5])


if __name__ == "__main__":
    unittest.main()
