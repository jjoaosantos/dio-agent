# 🤖 DIO Agent Evoluído

> Esse é um projeto de laboratório, seguindo os exercícios propostos no bootcamp DIO - Santander - Cibersegurança do Zero a prática.

A atividade pertence ao Projeto Final: Solução Inteligente com Agentes de IA.

---

## Especialização

Escolhi a especialização de **"melhoria de projeto"** para auxiliar o estudante a melhorar seu código. O Agente baseia-se em técnicas consolidas e frameworks utilizados por profissionais da área para aumentar a performance e eficiência da aplicação desenvolvida

- Refatoração: O processo sistemático para melhorar a estrutura, a legibilidade e a eficiência de um programa.
- Código limpo: desenvolvimento de código simples e de fácil entendimento.
- Qualidade e performance: garantir que o código seja confiável, seguro e fácil de manter, assegurando que ele execute tarefas usando o mínimo de tempo e recursos.

---

## Como rodar

Para iniciar, utilizei o seguinte comando: 

         Atue como um especialista em refatoração de código para deixar o código funcional e limpo, trazendo segurança e conformidade. Analise o arquivo app.py e faça melhorias.

O agente retornou uma descrição das melhorias aplicadas, um novo arquivo foi criado na pasta tests/test_app.py:

```
Refatorei agent/app.py:5 para usar parâmetros na consulta SQL, bloqueando a injeção de
SQL. Também reduzi o retorno da consulta a SELECT 1, garanti o fechamento da conexão e
adicionei tipagem à função.

Criei testes em tests/test_app.py para validar login correto e rejeição de uma tentativa
de injeção. Os dois testes passaram, assim como a verificação de sintaxe.

Ponto pendente: o código ainda compara a senha diretamente com o valor armazenado no
banco. Isso pressupõe senhas em texto puro; para uso em produção, será necessária uma
migração para hashes de senha. Sem conhecer o esquema atual do banco, não alterei esse
contrato.
```

**Tabela Resumo**

```
Área: Segurança SQL
Melhoria realizada: Parâmetros ? na consulta, em vez de interpolar valores
Benefício: Reduz o risco de injeção de SQL
────────────────────────────────────────
Área: Consulta
Melhoria realizada: SELECT 1 com LIMIT 1
Benefício: Busca apenas o necessário para verificar o login
────────────────────────────────────────
Área: Conexão
Melhoria realizada: Fechamento garantido com closing
Benefício: Evita deixar conexões abertas
────────────────────────────────────────
Área: Legibilidade
Melhoria realizada: Tipos adicionados aos parâmetros e ao retorno
Benefício: Deixa explícito o uso esperado da função
────────────────────────────────────────
Área: Testes
Melhoria realizada: Testes para credenciais válidas e tentativa de injeção
Benefício: Confirma os comportamentos principais

Pendente: as senhas ainda são comparadas diretamente com os valores do banco. Para
produção, será necessário armazená-las como hashes e migrar o esquema.
```
## Análise das melhorias

As alterações são importantes porque corrigem uma vulnerabilidade bastante comum em aplicações que utilizam banco de dados: a SQL Injection. A seguir, analise cada alteração, seus benefícios e os efeitos práticos.

**Importações**
```
import os
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
```
Um ponto positivo é a utilização de tempfile, que permite executar os testes em um ambiente isolado, sem interferir diretamente no banco de dados da aplicação.

**1.2. Configuração do ambiente — setUp()**
```
def setUp(self):
    self.original_directory = Path.cwd()
    self.temp_directory = tempfile.TemporaryDirectory()
    os.chdir(self.temp_directory.name)
```
- Guarda o diretório original.
- Cria um diretório temporário.
- Isola o banco de dados utilizado nos testes.

**1.3. Fechamento da conexão**
```
with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
    with conexao:
        ...
```
- A utilização de closing() garante o fechamento da conexão.
- O with conexao controla a transação: confirma as alterações quando não há exceções e realiza rollback quando necessário.
  
**1.4. Limpeza — tearDown()**
```
def tearDown(self):
    os.chdir(self.original_directory)
    self.temp_directory.cleanup()
```
- O código restaura o diretório e remove os arquivos temporários.

**1.5. Teste de autenticação correta**
```
def test_fazer_login_accepts_matching_credentials(self):
    self.assertEqual(
        fazer_login("admin", "senha-segura"), "Acesso Permitido!"
    )
```
- Valida o cenário positivo de autenticação.
- Garante que as melhorias de segurança não comprometam o funcionamento normal do login.

**1.6. Teste de SQL Injection**
```
def test_fazer_login_rejects_sql_injection(self):
    self.assertEqual(
        fazer_login("admin' --", "senha-incorreta"), "Acesso Negado!"
    )
```
- Tentativas de injeção no campo de senha.
- Entradas com aspas simples e duplas.
- Operadores SQL utilizados em tentativas de manipulação.
- Entradas vazias e valores inesperados.
---

## 🗂️ Estrutura do repositório
OBS.: arquivos dentro de "{}" foram os arquivos criados ou alterados.
```
dio-agent/
├── {README.md}              Este guia
├── {AGENTS.md}              Definição do agente (lida pelo harness), foi implementado o campo de "Improvement Skills".
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO
│       └── {improvement-basics.md }    conhecimento básico acerca de técnicas de melhoria de código.
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
│    └──{improvement-analysis}
│        ├── README.MD       explicação geral do comportamento esperado do agente.
│         └── SKILL.MD        contém as habilidades e forma de atuação do agente.            
├── {tests}                  criado pelo agente
│    └──{test_app.py}
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
    
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
