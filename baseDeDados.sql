
-- Banco de dados fictício para farmácia
CREATE DATABASE farmacia;
USE farmacia;

-- Tabela de produtos
CREATE TABLE produtos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    categoria VARCHAR(50),
    preco DECIMAL(10,2),
    estoque INT
);

-- Tabela de clientes
CREATE TABLE clientes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(100),
    telefone VARCHAR(20)
);

-- Tabela de pedidos
CREATE TABLE pedidos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    cliente_id INT,
    data_pedido DATE,
    valor_total DECIMAL(10,2),
    FOREIGN KEY (cliente_id) REFERENCES clientes(id)
);

-- Inserindo dados fictícios
INSERT INTO produtos (nome, categoria, preco, estoque) VALUES
('Paracetamol 500mg', 'Medicamento', 12.50, 100),
('Dipirona 1g', 'Medicamento', 15.00, 80),
('Vitamina C', 'Suplemento', 25.00, 50);

INSERT INTO clientes (nome, email, telefone) VALUES
('João Silva', 'joao@email.com', '11999999999'),
('Maria Souza', 'maria@email.com', '11988888888');

INSERT INTO pedidos (cliente_id, data_pedido, valor_total) VALUES
(1, '2026-01-20', 37.50),
(2, '2026-01-21', 25.00);
