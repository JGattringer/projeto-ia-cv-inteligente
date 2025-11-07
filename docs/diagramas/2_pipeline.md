# DIAGRAMA DO PIPELINE DE DADOS
## Fluxo de Transformação de Dados

```mermaid
graph LR
    subgraph Entrada ["📥 ENTRADA"]
        CV[CV Base<br/>Texto Bruto]
        Vaga[Descrição Vaga<br/>Texto Bruto]
    end

    subgraph PreProcessamento ["⚙️ PRÉ-PROCESSAMENTO"]
        Parse1[Parsing do CV<br/>Identificar Seções]
        Parse2[Parsing da Vaga<br/>Extrair Requisitos]
        KeyExt[Extração Keywords<br/>Modelo IA]
    end

    subgraph EngPrompt ["🔧 ENGENHARIA DE PROMPT"]
        Context[Construção Contexto<br/>Few-Shot Examples]
        PCAF[Aplicação PCAF<br/>Persona + Contexto<br/>Ação + Formato]
        Final[Prompt Final<br/>Estruturado]
    end

    subgraph ModeloIA ["🤖 MODELO HUGGING FACE"]
        Tokenize[Tokenização<br/>AutoTokenizer]
        Model[google/flan-t5-base<br/>Seq2Seq Model]
        Generate[Geração de Texto<br/>Temperature: 0.7<br/>Max Length: 512]
    end

    subgraph PosProcessamento ["✨ PÓS-PROCESSAMENTO"]
        Clean[Limpeza Output<br/>Remover Artefatos]
        Struct[Estruturação<br/>Seções do CV]
        Enrich[Enriquecimento<br/>Adicionar Metadata]
    end

    subgraph Saida ["📤 SAÍDA"]
        CVPers[Currículo<br/>Personalizado]
        Meta[Metadados<br/>Keywords, Modelo, Tipo]
        JSON[Output Estruturado<br/>JSON/Texto]
    end

    CV --> Parse1
    Vaga --> Parse2
    Vaga --> KeyExt

    Parse1 --> Context
    Parse2 --> Context
    KeyExt --> PCAF

    Context --> PCAF
    PCAF --> Final

    Final --> Tokenize
    Tokenize --> Model
    Model --> Generate

    Generate --> Clean
    Clean --> Struct
    Struct --> Enrich

    Enrich --> CVPers
    Enrich --> Meta
    CVPers --> JSON
    Meta --> JSON

    style Entrada fill:#E8F5E9
    style PreProcessamento fill:#FFF3E0
    style EngPrompt fill:#E3F2FD
    style ModeloIA fill:#F3E5F5
    style PosProcessamento fill:#FCE4EC
    style Saida fill:#E0F2F1
```

## Detalhamento do Pipeline

### 1. ENTRADA (Input Layer)
- **CV Base**: Documento texto do candidato com experiências, formação e habilidades
- **Descrição da Vaga**: Texto com requisitos, responsabilidades e qualificações

### 2. PRÉ-PROCESSAMENTO
- **Parsing do CV**: Identifica seções (experiência, formação, habilidades)
- **Parsing da Vaga**: Extrai requisitos obrigatórios e desejáveis
- **Extração de Keywords**: Usa IA para identificar termos técnicos chave

### 3. ENGENHARIA DE PROMPT (Camada Crítica)
- **Construção de Contexto**: Organiza dados + exemplos (Few-Shot)
- **Aplicação PCAF**:
  - **P**ersona: Define papel da IA (especialista em currículos)
  - **C**ontexto: Fornece situação completa
  - **A**ção: Especifica tarefas detalhadas
  - **F**ormato: Define estrutura do output
- **Prompt Final**: Texto estruturado pronto para o modelo

### 4. MODELO HUGGING FACE
- **Tokenização**: Converte texto em tokens usando AutoTokenizer
- **Modelo FLAN-T5**: Processa com arquitetura Seq2Seq
- **Geração**: Produz texto com parâmetros controlados

### 5. PÓS-PROCESSAMENTO
- **Limpeza**: Remove tokens especiais e artefatos
- **Estruturação**: Organiza em seções padronizadas
- **Enriquecimento**: Adiciona metadados e estatísticas

### 6. SAÍDA (Output Layer)
- **Currículo Personalizado**: Texto adaptado à vaga
- **Metadados**: Informações sobre processamento
- **JSON Estruturado**: Formato consumível por outras aplicações

## Tecnologias por Etapa

| Etapa | Tecnologia |
|-------|------------|
| Tokenização | Hugging Face Tokenizers |
| Modelo IA | google/flan-t5-base |
| Pipeline | Transformers Pipeline API |
| Parsing | Python string processing |
| Output | JSON + Text formatting |
