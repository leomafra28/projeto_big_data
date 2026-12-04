CREATE DATABASE Tabela_BigData if NOT EXISTS;

CREATE TABLE produtos if NOT EXISTS (
    id INT PRIMARY KEY,
    produto VARCHAR(50) NOT NULL,
    categoria VARCHAR(50) NOT NULL,
    preco DECIMAL(10,2) NOT NULL,
    nota DECIMAL(10,2) NOT NULL,
    quantidade_vendas INT NOT NULL;
)