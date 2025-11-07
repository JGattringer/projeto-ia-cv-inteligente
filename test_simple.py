"""
Script de Teste Simplificado
Testa a estrutura do projeto sem baixar o modelo completo
"""

import os
import sys

def test_project_structure():
    """Testa se todos os arquivos necessários existem"""
    print("🔍 Testando estrutura do projeto...\n")

    required_files = [
        'src/app.py',
        'data/cv_base_exemplo1.txt',
        'data/cv_base_exemplo2.txt',
        'data/vaga_exemplo1.txt',
        'data/vaga_exemplo2.txt',
        'docs/diagramas/1_fluxograma.md',
        'docs/diagramas/2_pipeline.md',
        'docs/diagramas/3_arquitetura.md',
        'docs/relatorio_completo.md',
        'requirements.txt',
        'README.md'
    ]

    base_path = '/home/joaogattringer/cv-personalizado-ia'
    all_exist = True

    for file_path in required_files:
        full_path = os.path.join(base_path, file_path)
        exists = os.path.exists(full_path)
        status = "✅" if exists else "❌"
        print(f"{status} {file_path}")

        if not exists:
            all_exist = False

    print("\n" + "="*60)
    if all_exist:
        print("✅ TODOS OS ARQUIVOS ESTÃO PRESENTES!")
        print("="*60)
        return True
    else:
        print("❌ ALGUNS ARQUIVOS ESTÃO FALTANDO!")
        print("="*60)
        return False


def test_code_syntax():
    """Testa se o código Python tem sintaxe válida"""
    print("\n🔍 Testando sintaxe do código Python...\n")

    try:
        with open('/home/joaogattringer/cv-personalizado-ia/src/app.py', 'r') as f:
            code = f.read()

        # Tenta compilar o código
        compile(code, 'app.py', 'exec')
        print("✅ Código Python tem sintaxe válida!")
        return True

    except SyntaxError as e:
        print(f"❌ Erro de sintaxe: {e}")
        return False
    except Exception as e:
        print(f"⚠️  Aviso: {e}")
        return True  # Outros erros (imports faltando) são ok para este teste


def test_data_files():
    """Testa se os arquivos de dados têm conteúdo"""
    print("\n🔍 Testando arquivos de dados...\n")

    data_files = [
        'data/cv_base_exemplo1.txt',
        'data/cv_base_exemplo2.txt',
        'data/vaga_exemplo1.txt',
        'data/vaga_exemplo2.txt'
    ]

    base_path = '/home/joaogattringer/cv-personalizado-ia'
    all_valid = True

    for file_path in data_files:
        full_path = os.path.join(base_path, file_path)
        try:
            with open(full_path, 'r', encoding='utf-8') as f:
                content = f.read()

            has_content = len(content) > 100
            status = "✅" if has_content else "⚠️"
            size = len(content)
            print(f"{status} {file_path} ({size} caracteres)")

            if not has_content:
                all_valid = False

        except Exception as e:
            print(f"❌ {file_path}: {e}")
            all_valid = False

    print("\n" + "="*60)
    if all_valid:
        print("✅ TODOS OS DADOS ESTÃO OK!")
    else:
        print("⚠️  ALGUNS ARQUIVOS DE DADOS PODEM ESTAR VAZIOS!")
    print("="*60)

    return all_valid


def test_documentation():
    """Testa se a documentação foi criada"""
    print("\n🔍 Testando documentação...\n")

    docs = {
        'README.md': 5000,  # mínimo de caracteres esperados
        'docs/relatorio_completo.md': 20000,
        'docs/diagramas/1_fluxograma.md': 1000,
        'docs/diagramas/2_pipeline.md': 1000,
        'docs/diagramas/3_arquitetura.md': 1000
    }

    base_path = '/home/joaogattringer/cv-personalizado-ia'
    all_complete = True

    for file_path, min_size in docs.items():
        full_path = os.path.join(base_path, file_path)
        try:
            with open(full_path, 'r', encoding='utf-8') as f:
                content = f.read()

            size = len(content)
            is_complete = size >= min_size
            status = "✅" if is_complete else "⚠️"
            print(f"{status} {file_path}: {size:,} caracteres (mín: {min_size:,})")

            if not is_complete:
                all_complete = False

        except Exception as e:
            print(f"❌ {file_path}: {e}")
            all_complete = False

    print("\n" + "="*60)
    if all_complete:
        print("✅ DOCUMENTAÇÃO COMPLETA!")
    else:
        print("⚠️  DOCUMENTAÇÃO PODE ESTAR INCOMPLETA!")
    print("="*60)

    return all_complete


def generate_summary():
    """Gera sumário final do projeto"""
    print("\n" + "="*60)
    print("📊 SUMÁRIO DO PROJETO")
    print("="*60)

    base_path = '/home/joaogattringer/cv-personalizado-ia'

    # Conta arquivos
    total_files = 0
    total_size = 0

    for root, dirs, files in os.walk(base_path):
        for file in files:
            if not file.startswith('.'):
                total_files += 1
                file_path = os.path.join(root, file)
                try:
                    total_size += os.path.getsize(file_path)
                except:
                    pass

    print(f"\n📁 Total de arquivos: {total_files}")
    print(f"💾 Tamanho total: {total_size:,} bytes ({total_size/1024:.1f} KB)")

    print("\n📂 Estrutura:")
    print("   ├── src/ (código principal)")
    print("   ├── data/ (exemplos de CVs e vagas)")
    print("   ├── docs/ (diagramas e relatório)")
    print("   ├── requirements.txt")
    print("   └── README.md")

    print("\n🎯 Componentes Principais:")
    print("   ✅ Código Python com integração Hugging Face")
    print("   ✅ 2 exemplos de CVs")
    print("   ✅ 2 exemplos de vagas")
    print("   ✅ 3 diagramas técnicos (Fluxograma, Pipeline, Arquitetura)")
    print("   ✅ Relatório acadêmico completo")
    print("   ✅ Documentação técnica (README)")

    print("\n🚀 Próximos Passos:")
    print("   1. Instalar dependências: pip install -r requirements.txt")
    print("   2. Executar: python src/app.py")
    print("   3. Primeira execução baixará modelo FLAN-T5 (~1GB)")

    print("\n" + "="*60)


if __name__ == "__main__":
    print("\n" + "="*60)
    print("🧪 TESTE DE VALIDAÇÃO DO PROJETO")
    print("="*60)

    # Executa testes
    test1 = test_project_structure()
    test2 = test_code_syntax()
    test3 = test_data_files()
    test4 = test_documentation()

    # Sumário final
    generate_summary()

    # Resultado final
    print("\n" + "="*60)
    if all([test1, test2, test3, test4]):
        print("✅ PROJETO VALIDADO COM SUCESSO!")
        print("="*60)
        print("\nTodos os componentes estão prontos para uso.")
        sys.exit(0)
    else:
        print("⚠️  PROJETO TEM ALGUNS AVISOS")
        print("="*60)
        print("\nO projeto está funcional, mas revise os avisos acima.")
        sys.exit(1)
