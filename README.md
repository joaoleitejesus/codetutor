# CodeTutor

Tutor web de Python para iniciantes, feito para o projeto final de APC (UnB). Em vez de entregar a resposta, o CodeTutor libera a ajuda aos poucos: o estudante tem até 3 tentativas, recebe uma dica leve no primeiro erro, uma dica mais direta no segundo e só depois a explicação.

**App publicado:** (https://codetutor-xtvhhxc8apkdgf5lckpvct.streamlit.app/)
**Autores:** João Leite de Jesus e Diovani Vinicius · Professor: Edison Ishikawa

## O que ele faz

- 112 exercícios em 4 assuntos (variáveis, condicionais, repetição e listas), 3 níveis e 4 formatos (múltipla escolha, prever a saída, completar o código e resposta curta).
- Correção automática, 2 dicas progressivas e explicação por exercício.
- Resposta vazia ou fora do formato não gasta tentativa.
- Retoma do primeiro exercício ainda não concluído do participante.
- Histórico de cada tentativa em SQLite (local) e no Supabase (nuvem), com código de participante.
- Exportação do histórico em CSV por uma área protegida por senha.
- Sem IA generativa em execução: tudo é regra e texto escrito pela equipe.

## Como rodar no seu computador

No Git Bash, dentro da pasta do projeto:

```bash
python -m venv .venv
source .venv/Scripts/activate      # no Linux ou Mac: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

O navegador abre em `http://localhost:8501`. Sem configuração extra, o histórico fica só no arquivo `data/historico.db`.

## Como rodar os testes

```bash
python -m unittest
```

Os testes também rodam sozinhos no GitHub Actions a cada envio (`.github/workflows/tests.yml`).

## Estrutura

| Pasta ou arquivo | Função |
| --- | --- |
| `app.py` | Interface em Streamlit. Só mostra telas e recebe respostas. |
| `codetutor/exercicios.py` | Carrega e valida os exercícios (contrato dos dados). |
| `codetutor/tutor.py` | Corrige a resposta, conta tentativas, libera dicas e explicação. |
| `codetutor/historico.py` | Histórico em SQLite e ponto de retomada. |
| `codetutor/nuvem.py` | Histórico no Supabase pela API REST, só com a biblioteca padrão. |
| `data/exercicios/` | Exercícios em JSON, um arquivo por assunto. |
| `data/pesquisa/` | Resultados anônimos do piloto (P01 a P12). |
| `analise/analise.py` | Gera as tabelas e o gráfico da pesquisa com pandas e matplotlib. |
| `tests/` | Testes automatizados (`unittest`). |
| `docs/` | Especificação, contrato dos exercícios, SQL do Supabase e diário de IA. |

O formato dos exercícios está em [`docs/contrato_exercicios.md`](docs/contrato_exercicios.md). Um exercício fora do padrão é recusado pelo validador com uma mensagem dizendo o que está errado.

## Publicação e nuvem (opcional)

No Streamlit Community Cloud o arquivo SQLite se perde quando o app reinicia. Para guardar o histórico fora do app:

1. Crie um projeto no Supabase e rode `docs/supabase.sql` no SQL Editor.
2. No painel Secrets do app, configure:

```toml
SUPABASE_URL = "https://SEU-PROJETO.supabase.co"
SUPABASE_KEY = "chave service_role do projeto"
SENHA_PESQUISADOR = "uma senha para baixar o CSV"
```

Nunca coloque essas chaves no repositório. Sem `SUPABASE_URL` e `SUPABASE_KEY`, o app funciona só com o SQLite local.

## Pesquisa (piloto)

12 voluntários em dois grupos de 6 (com e sem o app durante uma semana, de 23 a 28/11/2026), com pré-teste e pós-teste de 16 questões em duas formas equivalentes (A e B), alternadas. Para reproduzir as tabelas:

```bash
pip install pandas matplotlib
python analise/analise.py
```

| Grupo | Média pré | Média pós | Ganho médio |
| --- | --- | --- | --- |
| Com app | 8,8 | 9,5 | +0,7 |
| Sem app | 9,0 | 9,3 | +0,3 |

A diferença de 0,3 ponto é menor que uma questão, e nos dois grupos 3 pessoas subiram, 2 ficaram iguais e 1 caiu. Com 12 pessoas não há teste estatístico. O resultado é um indício, não uma prova. Durante o piloto o banco tinha 33 exercícios; hoje tem 112.

## Estado do projeto (MVP)

Implementado: exercícios, correção, dicas, explicação, retomada, histórico local e em nuvem, exportação, testes e publicação.

Não implementado (ficou para trabalhos futuros): diagnóstico inicial, painel de gráficos de progresso dentro do app, ranque, material de apoio e seleção adaptativa do próximo exercício (hoje a ordem é por assunto, nível e identificador).

## Uso de IA

O desenvolvimento usou assistentes de IA como apoio de estudo e revisão. O registro está em [`docs/diario_ia.md`](docs/diario_ia.md).
