# DIAGRAMA DE ARQUITETURA DO SISTEMA
## Arquitetura em Camadas

```mermaid
graph TB
    subgraph UI ["👤 CAMADA DE INTERFACE"]
        CLI[Interface CLI<br/>Python Script]
        Input[Input Handler<br/>Leitura de Arquivos]
        Output[Output Formatter<br/>Display Results]
    end

    subgraph AppLayer ["💼 CAMADA DE APLICAÇÃO"]
        Controller[Controlador Principal<br/>GeradorCurriculoPersonalizado]
        PromptEngine[Engine de Prompts<br/>- gerar_prompt_inicial<br/>- gerar_prompt_pcaf<br/>- extrair_palavras_chave]
        Validator[Validador<br/>Input/Output Quality]
    end

    subgraph AILayer ["🤖 CAMADA DE IA"]
        HFInterface[Interface Hugging Face<br/>Transformers Library]
        TokenizerLayer[Tokenizer<br/>AutoTokenizer]
        ModelLayer[Modelo T5<br/>AutoModelForSeq2SeqLM]
        Pipeline[Pipeline API<br/>text2text-generation]
    end

    subgraph DataLayer ["💾 CAMADA DE DADOS"]
        FileSystem[Sistema de Arquivos<br/>CVs e Vagas]
        Cache[Cache de Modelos<br/>Hugging Face Cache]
        Results[Resultados<br/>JSON/TXT Output]
    end

    subgraph External ["☁️ RECURSOS EXTERNOS"]
        HFHub[Hugging Face Hub<br/>hub.huggingface.co]
        Model[google/flan-t5-base<br/>Modelo Pré-treinado]
    end

    CLI --> Controller
    Input --> Controller
    Controller --> PromptEngine
    Controller --> Validator
    PromptEngine --> HFInterface
    Validator --> Output

    HFInterface --> TokenizerLayer
    HFInterface --> Pipeline
    TokenizerLayer --> ModelLayer
    Pipeline --> ModelLayer

    Controller --> FileSystem
    ModelLayer --> Cache
    Output --> Results

    HFInterface -.Download Inicial.-> HFHub
    HFHub -.Fornece Modelo.-> Model
    Model -.Armazena Localmente.-> Cache

    style UI fill:#E3F2FD
    style AppLayer fill:#FFF3E0
    style AILayer fill:#F3E5F5
    style DataLayer fill:#E8F5E9
    style External fill:#FFEBEE
```

## Descrição das Camadas

### 1. CAMADA DE INTERFACE (Presentation Layer)
**Responsabilidade**: Interação com usuário

- **CLI**: Interface de linha de comando
- **Input Handler**: Lê arquivos de CV e vaga
- **Output Formatter**: Formata e exibe resultados

**Tecnologias**: Python I/O, argparse

---

### 2. CAMADA DE APLICAÇÃO (Business Logic Layer)
**Responsabilidade**: Lógica de negócio e orquestração

**Componentes**:
- **Controlador Principal**:
  - Classe `GeradorCurriculoPersonalizado`
  - Orquestra todo o fluxo
  - Gerencia estado da aplicação

- **Engine de Prompts**:
  - `gerar_prompt_inicial()`: Prompt básico
  - `gerar_prompt_otimizado_pcaf()`: Prompt com PCAF
  - `extrair_palavras_chave()`: Extração de keywords

- **Validador**:
  - Valida inputs (CV e vaga não vazios)
  - Verifica qualidade do output gerado

**Tecnologias**: Python OOP

---

### 3. CAMADA DE IA (AI Processing Layer)
**Responsabilidade**: Processamento com modelos de linguagem

**Componentes**:
- **Interface Hugging Face**: Abstração da biblioteca transformers
- **Tokenizer**: Converte texto ↔ tokens
- **Modelo T5**: Modelo Seq2Seq para geração
- **Pipeline API**: Simplifica uso do modelo

**Modelo Utilizado**:
```
Nome: google/flan-t5-base
Arquitetura: Text-to-Text Transfer Transformer
Parâmetros: 250M
Tarefas: Text Generation, Summarization, Q&A
```

**Tecnologias**:
- Hugging Face Transformers
- PyTorch
- FLAN-T5

---

### 4. CAMADA DE DADOS (Data Layer)
**Responsabilidade**: Persistência e armazenamento

**Componentes**:
- **File System**:
  - `/data`: CVs e vagas de exemplo
  - `/examples`: Outputs gerados

- **Cache de Modelos**:
  - `~/.cache/huggingface/`: Modelos baixados
  - Evita re-download

- **Results**: Armazena outputs em JSON/TXT

**Tecnologias**: Python File I/O, JSON

---

### 5. RECURSOS EXTERNOS (External Services)
**Responsabilidade**: Serviços de terceiros

**Componentes**:
- **Hugging Face Hub**: Repositório de modelos
- **Modelo Pré-treinado**: google/flan-t5-base hospedado remotamente

**Conexão**: Apenas no primeiro uso (download do modelo)

---

## Fluxo de Dados Completo

```
[Usuário]
   ↓
[CLI] → [Controller] → [Prompt Engine] → [PCAF Builder]
   ↓                                           ↓
[File System]                          [HF Interface]
                                              ↓
                                      [Tokenizer] → [Model T5]
                                              ↓
                                      [Generated Text]
                                              ↓
                                      [Validator] → [Formatter]
                                              ↓
                                         [Display]
```

## Padrões de Projeto Utilizados

1. **Singleton**: Instância única do modelo (economiza memória)
2. **Strategy**: Diferentes estratégias de prompt (inicial vs PCAF)
3. **Factory**: Criação de prompts baseado em tipo
4. **Facade**: Interface simplificada para Hugging Face

## Dependências Externas

```
transformers (Hugging Face)
    ↓
torch (PyTorch Backend)
    ↓
tokenizers (Processamento de Texto)
```

## Escalabilidade

### Atual (Monolítico)
- Execução local
- Processamento síncrono
- Cache local de modelos

### Futuro (Proposto)
- API REST (FastAPI)
- Processamento assíncrono (Celery)
- Cache distribuído (Redis)
- Deploy em cloud (AWS/GCP)
