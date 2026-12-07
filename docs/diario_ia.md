# Diário de uso de IA

### Projeto CodeTutor, APC, UnB. Autor deste diário: João Leite de Jesus.

Este diário descreve como usei assistentes de IA (principalmente o Claude e, no início, o GPT) durante o projeto. A parte do colega, Diovani Vinicius, que escreveu os exercícios, as dicas e as explicações, deve ser registrada por ele, caso tenha usado IA.

## Como usei a IA

Usei a IA como mentor técnico e como apoio de estudo, depuração, revisão e redação. Segui estas regras:

- Pedir primeiro a explicação do conceito e depois tentar escrever.
- Quando travava, pedir dicas pequenas antes do código. Quando o prazo apertou, aceitei código pronto, sempre com a explicação do porquê.
- Não aceitar código sem rodar: os testes (`python -m unittest`) e o app no navegador eram a conferência.
- Pedir crítica honesta das minhas decisões.
- Não usar IA generativa dentro do aplicativo: toda correção e toda dica vêm de regras e de textos escritos pela equipe.

Para ser claro sobre o que fiz e o que a IA fez, uso três níveis em cada etapa: **fiz eu**, **a IA explicou e eu implementei** e **a IA escreveu e eu li, rodei e integrei**.

## Diário por etapa

### Etapa 1. Ideia e especificação (setembro a 29/10)

- **Pedi:** ajuda para transformar a ideia (um site de apoio a quem aprende Python, sem API paga) em uma arquitetura. Com o GPT, gerei um guia chamado CodeTutor (Streamlit, núcleo separado da interface, JSON, SQLite e unittest) e pedi um documento ajustado para estudar e enviar ao colega.
- **Aprendi:** por que separar o núcleo da interface (o núcleo continua funcionando e testável mesmo se a tela der erro) e que o JSON serve como memória simples para guardar e buscar informações.
- **Nível:** a IA explicou, e eu decidi o escopo do projeto.

### Etapa 2. Contrato dos exercícios e validador (27/10)

- **Pedi:** como definir o formato JSON dos exercícios para o colega escrever questões sem quebrar o sistema.
- **Aprendi:** que o código deve conferir as regras (`codetutor/exercicios.py`) e recusar exercício fora do padrão com mensagem clara. Trabalhei em uma branch separada, `contrato-exercicios`.
- **Nível:** a IA explicou, e eu implementei o validador e os testes.

### Etapa 3. Núcleo do tutor e interface (11/11 a 13/11)

- **Pedi:** explicação de `st.session_state` e do fluxo de tentativas, dicas e próximo exercício na tela.
- **Fiz eu:** escrevi as funções `corrigir_resposta` e `avaliar_tentativa` em `codetutor/tutor.py`.
- **Quando travei:** pedi código pronto com explicação para a tela (o frontend em Streamlit), por causa do prazo da avaliação intermediária de 18/11.
- **Aprendi:** a regra das três tentativas (erro 1 dá a dica 1, erro 2 dá a dica 2, erro 3 mostra a explicação), que resposta vazia não gasta tentativa e como o Streamlit guarda estado entre cliques. Descobri que o Python do MSYS2 não instalava o Streamlit e passei a usar o Python 3.13 oficial em um `.venv`.
- **Nível:** a lógica de correção foi minha. Partes da tela foram escritas com a IA, e eu as li, liguei e testei.

### Etapa 4. Histórico, tema e publicação (a partir de 13/11)

- **Pedi:** histórico em SQLite, tema escuro, mascote e como publicar o app em um endereço aberto.
- **Aprendi:** o que é uma tabela e uma conexão SQLite, como o Streamlit Community Cloud faz deploy automático a cada push na `main` e que o arquivo SQLite local se perde quando o app reinicia na nuvem.
- **Nível:** a IA escreveu e explicou o histórico em SQLite e a parte visual. Eu li, rodei os testes, fiz os commits e a publicação.

### Etapa 5. Histórico na nuvem com Supabase (20/11 a 27/11)

- **Pedi:** uma forma de não perder os dados da pesquisa quando o app reiniciasse, sem pagar.
- **A IA escreveu:** `codetutor/nuvem.py` (chamadas à API REST com `urllib`, sem biblioteca extra), os testes desse módulo e o SQL da tabela `tentativas`.
- **Eu fiz:** criei o projeto no Supabase, configurei as chaves no painel Secrets, rodei os testes e conferi com uma tentativa real que apareceu na tabela.
- **Aprendi:** o que é uma API REST, a chave `service_role`, Row Level Security, o painel Secrets do Streamlit e por que a falha de rede não pode derrubar o app (as funções devolvem `False` ou `None`).

### Etapa 6. Desenho da pesquisa e provas (novembro)

- **Pedi:** um pacote com pré-teste, pós-teste e código de participante. Achei os testes fracos, porque meus colegas iam acertar tudo, e pedi sugestões. O resultado foram provas de 16 questões em duas formas equivalentes, A e B.
- **Aprendi:** por que alternar a forma entre pré e pós (contrabalanceamento), por que um grupo sem o app é necessário para comparar e por que, com 12 pessoas, não dá para fazer teste estatístico.
- **Conferência:** a IA calculou as respostas esperadas executando o código das questões e achou uma divergência na forma B (um valor que não fechava), corrigida antes da aplicação.
- **Nível:** a IA escreveu as questões e a análise. Eu defini o objetivo, separei os grupos pelas notas do pré-teste e apliquei os testes.

### Etapa 7. Coleta e imprevistos (23/11 a 02/12)

- **Problemas reais:** a tentativa do P99 não foi gravada porque o código não foi confirmado com Enter e o app gravou como anônimo. Apaguei a tabela `tentativas` sem querer e tive de recriar. O Supabase respondeu 404 por cache de esquema e precisei recarregar o esquema.
- **Aprendi:** a ler a mensagem de erro de uma API, a recriar uma tabela com SQL e a testar com `curl`.
- **Nível:** a IA indicou o diagnóstico e os comandos, e eu executei e confirmei.

### Etapa 8. Git e trabalho em dupla (02/12)

- **Pedi:** o que fazer com o pull request do Diovani, que apareceu com conflito.
- **Aprendi:** o que é um conflito de merge, como conferir com `comm` se havia ids só na `main` e o uso de `git checkout --ours` para manter minha versão depois de confirmar que nada se perderia.
- **Nível:** a IA deu os comandos e explicou, e eu os executei.

### Etapa 9. Análise, slides, roteiro e artigo (dezembro)

- **Pedi:** slides de conclusão na mesma paleta dos anteriores, roteiros de apresentação e de vídeo, o script de análise e um rascunho do artigo a partir do molde da disciplina.
- **A IA escreveu:** os rascunhos desses materiais, com base nos dados do projeto e nos resultados da pesquisa.
- **Eu fiz:** conferi os números contra a tabela de resultados, revisei as afirmações e decidi apresentar o resultado como indício, não como prova.

## Erros que aprendi a resolver

| Erro | Causa | Como resolvi |
| --- | --- | --- |
| Colar no terminal não funcionava | Atalho diferente no Git Bash | Usar Shift+Insert e conferir o NumLock |
| `FileNotFoundError` ao criar o zip do projeto | Caminho errado na pasta | Conferir a pasta com `ls` e `git status` antes de compactar |
| Streamlit não instalava | Python do MSYS2 em vez do oficial | Criar `.venv` com o Python 3.13 oficial |
| Tentativa do P99 não aparecia | O código do participante não foi confirmado com Enter | Gravou como "anônimo"; passei a orientar o Enter antes de começar |
| Tabela `tentativas` apagada | Tentei limpar uma linha e removi a tabela | Recriar com o SQL e recarregar o esquema |
| Supabase respondia 404 | Cache de esquema da API (PostgREST) | `notify pgrst, 'reload schema'` e teste com `curl` |
| Conflito no pull request | Duas versões dos mesmos arquivos de exercícios | `comm` para comparar ids e `git checkout --ours` |
| Teste da nuvem falhava com `KeyError` | O servidor falso lia o cabeçalho com maiúsculas diferentes (código escrito pela IA) | Ler os cabeçalhos em minúsculas no teste |
| Valor da forma B não fechava | Questão escrita com um número que não dava a saída esperada | Recalcular rodando o código e trocar o valor |

**Erros da própria IA que precisei corrigir:** o roteiro de apresentação descrevia a pesquisa com um único grupo, mas o estudo teve dois, e a explicação do resultado por "efeito teto" não se sustentava, porque a média inicial era de cerca de 56% do máximo. Ao conferir os números contra a tabela de resultados, esses pontos foram ajustados. Isso me ensinou a não aceitar texto de IA sem conferir com os dados.

## Reflexão final e declaração

**O que a IA fez bem:** explicou conceitos novos no momento em que eu precisava (estado no Streamlit, REST, merge), acelerou tarefas repetitivas e foi honesta, por exemplo ao apontar que os testes da pesquisa estavam fracos.

**Onde a IA escreveu mais código:** a integração com a nuvem (`nuvem.py`), seus testes, o SQL do Supabase e partes da tela. Li, testei e integrei esse código e entendo o que cada função faz, mas ainda não conseguiria escrevê-lo do zero sem consulta.

**O que eu faria diferente:** definir desde o início como os grupos da pesquisa seriam formados, escrever a seleção adaptativa de exercícios antes de montar as provas e anotar este diário ao longo do projeto, não no final.

**Declaração:** assumo a responsabilidade pelo conteúdo entregue. O aplicativo não usa IA generativa em execução. Os assistentes de IA foram usados como apoio de estudo, depuração, revisão e redação, e em partes do código descritas acima.


# Participação de Diovani Vinicius Medeiros Barros

Planejamento e organização inicial

Utilizei a IA como apoio na organização dos conteúdos de APC que seriam contemplados no banco de exercícios do CodeTutor.

Levantamento e organização dos assuntos da disciplina.

Discussão sobre os níveis de dificuldade e os formatos das questões.

Apoio na elaboração das primeiras questões do banco de exercícios.

Estruturação de dicas e explicações para auxiliar os estudantes durante a resolução dos exercícios.

Elaboração e revisão do banco de questões

A IA foi utilizada como ferramenta de apoio à produção e revisão dos exercícios de Python destinados aos diferentes assuntos de APC.

Sugestões de enunciados, alternativas, respostas esperadas, dicas e explicações.

Revisão das questões para identificar possíveis erros de lógica, ambiguidades e problemas de dificuldade.

Verificação da adequação dos exercícios aos conteúdos trabalhados na disciplina.

Discussão sobre a progressão de dificuldade entre os níveis.

Apoio na reformulação de questões para melhorar a clareza dos enunciados e a compreensão dos estudantes.

As sugestões geradas pela IA foram analisadas e adaptadas conforme os objetivos pedagógicos do projeto. A seleção, revisão e aprovação final das questões ficaram sob minha responsabilidade.

Organização, validação e documentação

A IA também foi utilizada como apoio em atividades técnicas relacionadas à manutenção e organização do banco de questões.

Orientações sobre a estrutura dos arquivos JSON e a organização dos exercícios por assunto.

Apoio na identificação e correção de problemas de formatação e estrutura.

Orientações sobre comandos Git, branches, commits e envio das alterações ao GitHub.

Auxílio na interpretação dos resultados dos testes e na conferência dos arquivos atualizados.

Apoio na compreensão do funcionamento do CodeTutor e na organização das informações para a documentação do projeto.

As alterações foram realizadas e verificadas no ambiente de desenvolvimento, com execução dos testes e conferência dos arquivos antes do envio ao repositório.

Considerações sobre o uso da IA

A Inteligência Artificial foi utilizada como ferramenta de apoio durante o desenvolvimento do banco de questões e dos materiais didáticos do CodeTutor, contribuindo para o planejamento, a elaboração e a revisão dos exercícios, além da resolução de dúvidas técnicas e da organização da documentação.

As respostas geradas foram tratadas como sugestões e não foram incorporadas automaticamente. Foi necessário avaliar sua correção, clareza e adequação aos objetivos do projeto.

As decisões finais sobre o conteúdo pedagógico, a revisão e aprovação dos exercícios e a execução das alterações no código e no repositório permaneceram sob minha responsabilidade.
