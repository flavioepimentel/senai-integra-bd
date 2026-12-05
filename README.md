Repositório demonstrativo para Aula 08 - Integração de Dados com Banco de Dados em Python



# ATIVIDADE PROPOSTA:

- A proposta desta atividade é desenvolver um programa em Python que integre dados de uma aplicação com um banco de dados. O programa deve realizar operações CRUD (Create, Read, Update, Delete) em uma tabela de banco de dados, manipulando informações de forma persistente e segura, utilizando bibliotecas apropriadas como sqlite3 ou similar.

## CONTEXTUALIZAÇÃO:

A TechStore, uma loja de eletrônicos e suprimentos de informática em franca expansão, triplicou seu volume de vendas e de clientes nos últimos seis meses. Até o momento, o gerente de operações, Sr. Roberto, controlava todo o estoque de produtos e os dados dos clientes utilizando planilhas eletrônicas avulsas, compartilhadas por e-mail entre os funcionários.

Com o aumento da equipe, o uso de planilhas tornou-se insustentável. Estão ocorrendo problemas graves:

- Perda de dados: Funcionários salvam versões antigas por cima das novas.
- Falta de integridade: Produtos com códigos duplicados e clientes sem telefone de contato cadastrado.
- Lentidão: Para saber se um produto está em estoque, o vendedor precisa abrir vários arquivos diferentes enquanto o cliente espera na linha.

Sempre que o computador de um funcionário desliga inesperadamente, os últimos cadastros do dia são perdidos, pois não há um salvamento automático e seguro (falta de persistência).

## A SUA MISSÃO:
A TechStore decidiu modernizar sua infraestrutura de TI e você foi contratado como Desenvolvedor(a) Júnior para criar o MVP (Produto Mínimo Viável) do novo Sistema de Gestão Interna. O seu líder técnico solicitou que você desenvolva uma aplicação em Python que abandone de vez as planilhas e integre as operações da loja a um Banco de Dados Relacional (podendo usar SQLite para esta prova de conceito ou MySQL).

O que o sistema precisa fazer (Requisitos do Negócio - CRUD). Para que o sistema seja útil no dia a dia da loja, ele deve ter um menu interativo (interface via terminal/console) claro e amigável para os vendedores, permitindo as seguintes operações fundamentais:
C (Create - Cadastrar): Inserir novos produtos que chegam no estoque (ex: Nome, Categoria, Quantidade e Preço).
R (Read - Consultar): Permitir que um vendedor pesquise e visualize todos os produtos disponíveis ou busque um item específico para informar ao cliente.
U (Update - Atualizar): Modificar a quantidade de um produto quando ocorrer uma venda, ou atualizar seu preço quando houver reajuste.
D (Delete - Excluir): Remover permanentemente do sistema produtos que saíram de linha e não serão mais comercializados.
Requisitos Técnicos do Líder da Equipe:
Tratamento de Erros: O sistema não pode "quebrar" se o banco de dados estiver fora do ar ou se o usuário digitar uma letra onde deveria digitar o preço (número). Você deve prever e tratar essas exceções.
Código Limpo: Você não trabalhará sozinho para sempre. O código deve estar modularizado (uso de funções para não repetir comandos SQL toda hora), com variáveis bem nomeadas (nada de x, y, z) e com comentários que expliquem a lógica para o próximo desenvolvedor que for assumir o projeto.