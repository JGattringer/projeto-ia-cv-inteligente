# FLUXOGRAMA DO SISTEMA
## Gerador de Currículos Personalizados por Vaga

```mermaid
flowchart TD
    Start([Início]) --> Input1[/Usuário fornece CV Base/]
    Input1 --> Input2[/Usuário fornece Descrição da Vaga/]

    Input2 --> Init[Inicializar Sistema<br/>Carregar Modelo Hugging Face]

    Init --> Extract[Extrair Palavras-chave<br/>da Descrição da Vaga]

    Extract --> Decision{Qual tipo de<br/>prompt usar?}

    Decision -->|Inicial| PromptBasic[Gerar Prompt Inicial<br/>Sem otimização]
    Decision -->|PCAF| PromptPCAF[Gerar Prompt Otimizado<br/>Método PCAF]

    PromptBasic --> BuildContext[Montar Contexto Completo<br/>CV + Vaga + Keywords]
    PromptPCAF --> BuildContext

    BuildContext --> SendAI[Enviar para Modelo IA<br/>google/flan-t5-base]

    SendAI --> Processing[Processamento pelo Modelo<br/>Text-to-Text Generation]

    Processing --> Generate[IA Gera Currículo<br/>Personalizado]

    Generate --> Format[Formatar Output<br/>Estruturar Seções]

    Format --> Quality{Qualidade<br/>satisfatória?}

    Quality -->|Não| Refine[Ajustar Temperatura<br/>ou Parâmetros]
    Refine --> SendAI

    Quality -->|Sim| Output[/Retornar Currículo<br/>Personalizado/]

    Output --> Metadata[Adicionar Metadados<br/>Keywords, Modelo, Prompt Tipo]

    Metadata --> Display[Exibir Resultado<br/>Formatado]

    Display --> End([Fim])

    style Start fill:#90EE90
    style End fill:#FFB6C1
    style SendAI fill:#87CEEB
    style Processing fill:#87CEEB
    style Generate fill:#87CEEB
    style Decision fill:#FFD700
    style Quality fill:#FFD700
    style PromptPCAF fill:#98FB98
```

## Legenda

**Verde Claro**: Início/Fim do processo
**Azul Claro**: Processamento com IA (Hugging Face)
**Amarelo**: Pontos de decisão
**Verde Menta**: Processo otimizado (PCAF)
**Branco**: Processos padrão

## Descrição das Etapas

1. **Entrada de Dados**: Usuário fornece CV base e descrição da vaga
2. **Inicialização**: Sistema carrega modelo FLAN-T5 do Hugging Face
3. **Extração de Keywords**: IA identifica palavras-chave técnicas da vaga
4. **Decisão de Prompt**: Sistema pode usar prompt básico ou otimizado (PCAF)
5. **Construção de Contexto**: Monta contexto completo com CV, vaga e keywords
6. **Processamento IA**: Modelo gera o currículo personalizado
7. **Validação**: Verifica qualidade do output
8. **Saída**: Retorna currículo personalizado com metadados
