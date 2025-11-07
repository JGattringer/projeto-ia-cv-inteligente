"""
Sistema de Geração de Currículos Personalizados por Vaga
Utiliza Hugging Face para adaptar currículos às descrições de vagas

Autor: Projeto Acadêmico - IA Aplicada
Modelo: Google FLAN-T5 (Hugging Face)
"""

from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM
import warnings
warnings.filterwarnings('ignore')


class GeradorCurriculoPersonalizado:
    """
    Classe principal para geração de currículos personalizados
    usando modelos de IA do Hugging Face
    """

    def __init__(self, modelo="google/flan-t5-base"):
        """
        Inicializa o gerador com o modelo especificado

        Args:
            modelo (str): Nome do modelo no Hugging Face
        """
        print(f"📦 Carregando modelo: {modelo}...")
        self.modelo_nome = modelo

        # Carrega tokenizer e modelo
        self.tokenizer = AutoTokenizer.from_pretrained(modelo)
        self.modelo = AutoModelForSeq2SeqLM.from_pretrained(modelo)

        # Cria pipeline de geração de texto
        self.generator = pipeline(
            "text2text-generation",
            model=self.modelo,
            tokenizer=self.tokenizer,
            max_length=512,
            temperature=0.7
        )

        print("✅ Modelo carregado com sucesso!\n")

    def extrair_palavras_chave(self, descricao_vaga):
        """
        Extrai palavras-chave técnicas da descrição da vaga

        Args:
            descricao_vaga (str): Texto da descrição da vaga

        Returns:
            list: Lista de palavras-chave identificadas
        """
        # Prompt simples para extração de keywords
        prompt = f"""Extract the main technical skills and keywords from this job description.
List only the skills, separated by commas.

Job Description:
{descricao_vaga}

Technical Skills:"""

        resultado = self.generator(prompt, max_length=100, num_return_sequences=1)
        keywords = resultado[0]['generated_text'].strip()

        return [k.strip() for k in keywords.split(',') if k.strip()]

    def gerar_prompt_inicial(self, cv_base, descricao_vaga):
        """
        Versão INICIAL do prompt (sem otimização PCAF)
        Usado apenas para demonstração no relatório

        Args:
            cv_base (str): Currículo base do candidato
            descricao_vaga (str): Descrição da vaga alvo

        Returns:
            str: Prompt inicial não otimizado
        """
        return f"""Adapt this resume for the job posting.

Resume:
{cv_base}

Job:
{descricao_vaga}

Adapted resume:"""

    def gerar_prompt_otimizado_pcaf(self, cv_base, descricao_vaga, palavras_chave):
        """
        Versão OTIMIZADA do prompt usando método PCAF

        PCAF:
        - P (Persona): Especialista em recrutamento e otimização de currículos
        - C (Contexto): Situação de candidatura + dados do CV e vaga
        - A (Ação): Passos específicos para personalização
        - F (Formato): Estrutura esperada do output

        Args:
            cv_base (str): Currículo base do candidato
            descricao_vaga (str): Descrição da vaga alvo
            palavras_chave (list): Keywords extraídas da vaga

        Returns:
            str: Prompt otimizado com PCAF
        """
        keywords_str = ", ".join(palavras_chave[:8])  # Limita a 8 keywords

        prompt = f"""[PERSONA]
You are an expert resume writer and ATS (Applicant Tracking System) optimization specialist with 10 years of experience.

[CONTEXT]
A candidate is applying for a specific job position. Their base resume needs to be customized to highlight relevant experience and include key technical skills mentioned in the job description. The goal is to pass ATS screening and attract recruiter attention.

[ACTION]
Please perform the following tasks:
1. Identify the most relevant experiences from the base resume that match the job requirements
2. Rewrite experience descriptions using action verbs and incorporating these keywords: {keywords_str}
3. Reorganize sections to prioritize the most relevant information first
4. Create a professional summary (2-3 lines) aligned with the job requirements
5. Ensure all technical skills from the job description that the candidate possesses are prominently listed

[FORMAT]
Return the customized resume in the following structure:

PROFESSIONAL SUMMARY:
[2-3 lines aligned with the position]

PROFESSIONAL EXPERIENCE:
[Reorganized and rewritten experiences with relevant keywords]

TECHNICAL SKILLS:
[Skills prioritized based on job requirements]

---
BASE RESUME:
{cv_base}

JOB DESCRIPTION:
{descricao_vaga}

---
CUSTOMIZED RESUME:"""

        return prompt

    def personalizar_curriculo(self, cv_base, descricao_vaga, usar_pcaf=True):
        """
        Função principal que gera o currículo personalizado

        Args:
            cv_base (str): Currículo base do candidato
            descricao_vaga (str): Descrição da vaga
            usar_pcaf (bool): Se True, usa prompt otimizado PCAF

        Returns:
            dict: Contém o currículo personalizado e metadados
        """
        print("🔍 Extraindo palavras-chave da vaga...")
        palavras_chave = self.extrair_palavras_chave(descricao_vaga)
        print(f"✅ Keywords identificadas: {', '.join(palavras_chave[:5])}...\n")

        # Escolhe o tipo de prompt
        if usar_pcaf:
            print("📝 Usando Prompt Otimizado (PCAF)...")
            prompt = self.gerar_prompt_otimizado_pcaf(cv_base, descricao_vaga, palavras_chave)
        else:
            print("📝 Usando Prompt Inicial (não otimizado)...")
            prompt = self.gerar_prompt_inicial(cv_base, descricao_vaga)

        # Gera o currículo personalizado
        print("🤖 Gerando currículo personalizado com IA...\n")
        resultado = self.generator(
            prompt,
            max_length=512,
            num_return_sequences=1,
            do_sample=True,
            temperature=0.7
        )

        cv_personalizado = resultado[0]['generated_text']

        return {
            'cv_personalizado': cv_personalizado,
            'palavras_chave': palavras_chave,
            'prompt_usado': 'PCAF Otimizado' if usar_pcaf else 'Inicial',
            'modelo': self.modelo_nome
        }


def formatar_output(resultado):
    """
    Formata o resultado para exibição legível

    Args:
        resultado (dict): Dicionário retornado por personalizar_curriculo()
    """
    print("=" * 80)
    print("✨ CURRÍCULO PERSONALIZADO GERADO COM SUCESSO ✨")
    print("=" * 80)
    print(f"\n📌 Modelo utilizado: {resultado['modelo']}")
    print(f"📌 Tipo de prompt: {resultado['prompt_usado']}")
    print(f"📌 Palavras-chave incorporadas: {', '.join(resultado['palavras_chave'][:8])}")
    print("\n" + "-" * 80)
    print("📄 CURRÍCULO PERSONALIZADO:")
    print("-" * 80)
    print(resultado['cv_personalizado'])
    print("\n" + "=" * 80)


# Exemplo de uso direto
if __name__ == "__main__":
    print("\n" + "=" * 80)
    print("🎯 SISTEMA DE GERAÇÃO DE CURRÍCULOS PERSONALIZADOS")
    print("=" * 80 + "\n")

    # Exemplo de CV base
    cv_exemplo = """
João Silva
Email: joao.silva@email.com | Telefone: (11) 98765-4321

EXPERIÊNCIA PROFISSIONAL:

Desenvolvedor Python | Tech Solutions Ltda | 2022 - 2024
- Desenvolvimento de aplicações web usando Django e Flask
- Criação de APIs REST para integração de sistemas
- Automação de processos internos com scripts Python
- Trabalho em equipe usando Git e metodologias ágeis

Analista de Dados | Data Corp | 2021 - 2022
- Análise de grandes volumes de dados usando Python e SQL
- Criação de dashboards em Power BI
- Desenvolvimento de queries complexas em PostgreSQL
- Geração de relatórios gerenciais

FORMAÇÃO:
Bacharelado em Ciência da Computação | Universidade XYZ | 2017-2021

HABILIDADES TÉCNICAS:
Python, Django, Flask, SQL, PostgreSQL, Git, APIs REST, Excel, Power BI
"""

    vaga_exemplo = """
VAGA: Desenvolvedor Backend Python Sênior

REQUISITOS:
- 3+ anos de experiência com Python
- Experiência sólida com Django e Django REST Framework
- Conhecimento em bancos de dados relacionais (PostgreSQL)
- Experiência com desenvolvimento de APIs RESTful
- Conhecimento de Docker e containerização
- Familiaridade com práticas de CI/CD
- Experiência com testes automatizados

DESEJÁVEL:
- Conhecimento de arquitetura de microsserviços
- Experiência com AWS ou outras clouds
- Conhecimento de Redis/Celery para processamento assíncrono

RESPONSABILIDADES:
- Desenvolver e manter APIs backend escaláveis
- Implementar testes automatizados
- Colaborar com equipe de frontend
- Participar de code reviews
"""

    # Inicializa o gerador
    gerador = GeradorCurriculoPersonalizado()

    # Gera versão com prompt inicial (para comparação)
    print("\n🔸 TESTE 1: Usando Prompt Inicial (não otimizado)")
    print("-" * 80)
    resultado_inicial = gerador.personalizar_curriculo(
        cv_exemplo,
        vaga_exemplo,
        usar_pcaf=False
    )
    formatar_output(resultado_inicial)

    print("\n\n")

    # Gera versão com prompt PCAF otimizado
    print("🔸 TESTE 2: Usando Prompt PCAF Otimizado")
    print("-" * 80)
    resultado_pcaf = gerador.personalizar_curriculo(
        cv_exemplo,
        vaga_exemplo,
        usar_pcaf=True
    )
    formatar_output(resultado_pcaf)

    print("\n✅ Demonstração concluída!")
    print("💡 Compare os resultados acima para ver a diferença entre os prompts\n")
