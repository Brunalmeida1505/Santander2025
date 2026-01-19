# Sistema de Mensagens Promocionais para Supermercado 🛒

## 📋 Descrição

Este projeto implementa um sistema automatizado de geração de mensagens promocionais personalizadas para clientes de supermercado. O sistema lê dados de clientes de um arquivo CSV, atribui mensagens promocionais específicas para cada cliente e exporta os resultados para um novo arquivo CSV.

## 🚀 Funcionalidades

- ✅ Leitura de dados de clientes a partir de arquivo CSV
- ✅ Geração de mensagens promocionais personalizadas por cliente
- ✅ Adição de coluna de promoções ao dataset original
- ✅ Exportação dos dados enriquecidos para novo arquivo CSV
- ✅ Exibição dos resultados no console

## 📁 Estrutura do Projeto

```
.
├── main.py                        # Script principal do projeto
├── Supermercado.csv              # Arquivo de entrada com dados dos clientes
├── Supermercado_mensagens.csv    # Arquivo de saída com mensagens promocionais
└── README.md                     # Este arquivo
```

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**
- **Pandas**: Biblioteca para manipulação e análise de dados

## 📦 Pré-requisitos

Antes de executar o projeto, certifique-se de ter instalado:

- Python 3.x
- Pandas

### Instalação das Dependências

```bash
pip install pandas
```

## ▶️ Como Executar

1. Certifique-se de que o arquivo `Supermercado.csv` está no mesmo diretório do script
2. Execute o script principal:

```bash
python main.py
```

3. O arquivo `Supermercado_mensagens.csv` será gerado automaticamente com as mensagens promocionais

## 📊 Formato dos Dados

### Arquivo de Entrada (Supermercado.csv)
```csv
UserID,cliente
1,Ana
2,Joana
3,Frederico
4,Caio
```

### Arquivo de Saída (Supermercado_mensagens.csv)
```csv
UserID,cliente,promo
1,Ana,"Somente hoje, arroz por apenas R$19,99! 🍚"
2,Joana,Super oferta em feijão! Aproveite! 🫘
3,Frederico,Oportunidade única em carnes! 🥩
4,Caio,Toda sessão de limpeza com 15% de desconto! 🧼
```

## 💡 Como Funciona

1. **Leitura dos Dados**: O script lê o arquivo CSV contendo os dados dos clientes
2. **Inicialização**: Cada registro de cliente recebe um campo vazio para promoções
3. **Atribuição de Mensagens**: A função `generate_ai_news()` atribui mensagens promocionais específicas para cada cliente baseado no nome
4. **Enriquecimento dos Dados**: As mensagens são adicionadas ao dataset original
5. **Exportação**: Os dados enriquecidos são salvos em um novo arquivo CSV
6. **Visualização**: Os resultados são exibidos no console

## 🎯 Mensagens Promocionais

O sistema contém as seguintes mensagens pré-definidas:

- **Ana**: Promoção de arroz
- **Joana**: Oferta de feijão
- **Frederico**: Desconto em carnes
- **Caio**: Desconto na sessão de limpeza

## 🔧 Customização

Para adicionar novos clientes ou modificar as mensagens, edite o dicionário `mensagens` na função `generate_ai_news()`:

```python
mensagens = {
    "NomeCliente": "Mensagem promocional personalizada",
    # Adicione mais clientes aqui
}
```

## 📝 Notas

- O código comentado no início do arquivo mostra uma implementação anterior que utilizava a API OpenAI para geração dinâmica de mensagens
- A implementação atual utiliza mensagens pré-definidas para maior controle e previsibilidade
- O arquivo de saída é codificado em UTF-8 com BOM (`utf-8-sig`) para garantir compatibilidade com Excel

## 🤝 Contribuições

Sugestões e melhorias são bem-vindas! Sinta-se à vontade para fazer um fork do projeto e enviar pull requests.

## 📄 Licença

Este projeto é de uso livre para fins educacionais e comerciais.

---

**Desenvolvido com ❤️ para otimização de campanhas de marketing em supermercados**
