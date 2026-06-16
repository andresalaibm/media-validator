# 🔧 Guia de Solução de Problemas - macOS

## Problema: "ModuleNotFoundError: No module named '_tkinter'"

### Causa
O Python instalado via Homebrew (Python 3.14) não inclui o tkinter por padrão.

### Soluções

#### Solução 1: Instalar python-tk via Homebrew (Recomendado)
```bash
brew install python-tk@3.14
```

Depois, recrie o ambiente virtual:
```bash
cd /Users/andresala/Desktop/media_validator
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### Solução 2: Usar Python do python.org
1. Baixe e instale Python de https://www.python.org/downloads/
2. Este Python já inclui tkinter
3. Use este Python para criar o venv:
```bash
cd /Users/andresala/Desktop/media_validator
rm -rf venv
/Library/Frameworks/Python.framework/Versions/3.X/bin/python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### Solução 3: Usar o Python do sistema (se disponível)
```bash
cd /Users/andresala/Desktop/media_validator
rm -rf venv
/usr/bin/python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## Problema: "externally-managed-environment"

### Causa
Python 3.14+ do Homebrew usa PEP 668 que previne instalação de pacotes no sistema.

### Solução
**SEMPRE use um ambiente virtual (venv):**

```bash
cd /Users/andresala/Desktop/media_validator

# Criar venv
python3 -m venv venv

# Ativar venv
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Executar aplicação
cd src
python gui.py
```

---

## Problema: "pyinstaller: command not found"

### Causa
PyInstaller não está instalado ou não está no PATH.

### Solução
```bash
cd /Users/andresala/Desktop/media_validator
source venv/bin/activate
pip install pyinstaller
pyinstaller media_validator.spec
```

---

## Problema: "FFmpeg not found"

### Solução
```bash
brew install ffmpeg
```

Verifique a instalação:
```bash
ffmpeg -version
ffprobe -version
```

---

## 🚀 Processo Completo de Setup (Passo a Passo)

### 1. Instalar Dependências do Sistema
```bash
# Instalar Homebrew (se não tiver)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Instalar FFmpeg
brew install ffmpeg

# Instalar Python com tkinter
brew install python-tk@3.14
```

### 2. Configurar o Projeto
```bash
cd /Users/andresala/Desktop/media_validator

# Usar o script automatizado
./setup_and_build_mac.sh
```

OU manualmente:

```bash
# Criar ambiente virtual
python3 -m venv venv

# Ativar ambiente virtual
source venv/bin/activate

# Atualizar pip
pip install --upgrade pip

# Instalar dependências
pip install -r requirements.txt
```

### 3. Executar a Aplicação
```bash
# Com venv ativado
cd src
python gui.py
```

### 4. Construir Executável
```bash
# Com venv ativado
cd /Users/andresala/Desktop/media_validator
pyinstaller media_validator.spec
```

O app estará em: `dist/MediaValidator.app`

---

## 📝 Comandos Úteis

### Ativar ambiente virtual
```bash
cd /Users/andresala/Desktop/media_validator
source venv/bin/activate
```

### Desativar ambiente virtual
```bash
deactivate
```

### Verificar Python e tkinter
```bash
python3 --version
python3 -c "import tkinter; print('tkinter OK')"
```

### Limpar builds anteriores
```bash
cd /Users/andresala/Desktop/media_validator
rm -rf build dist
```

### Reinstalar dependências
```bash
source venv/bin/activate
pip install --upgrade -r requirements.txt
```

---

## 🎯 Script Automatizado

Use o script `setup_and_build_mac.sh` que faz tudo automaticamente:

```bash
cd /Users/andresala/Desktop/media_validator
./setup_and_build_mac.sh
```

Este script:
- ✅ Cria ambiente virtual
- ✅ Instala dependências
- ✅ Verifica tkinter
- ✅ Constrói o aplicativo
- ✅ Fornece instruções claras

---

## 🆘 Ainda com Problemas?

### Verificar versão do Python
```bash
python3 --version
which python3
```

### Verificar se tkinter está disponível
```bash
python3 -c "import tkinter; tkinter._test()"
```

### Verificar FFmpeg
```bash
which ffmpeg
ffmpeg -version
```

### Logs de erro
Se o build falhar, verifique:
- `build/` - logs de build
- Terminal output - mensagens de erro

### Reinstalação completa
```bash
cd /Users/andresala/Desktop/media_validator
rm -rf venv build dist
./setup_and_build_mac.sh
```

---

## 💡 Dicas

1. **Sempre use venv** - Nunca instale pacotes globalmente
2. **Ative o venv** - Antes de executar qualquer comando Python
3. **Use python-tk** - Instale via Homebrew para melhor compatibilidade
4. **Verifique FFmpeg** - Necessário para processar mídia
5. **Limpe builds** - Se tiver problemas, delete `build/` e `dist/`

---

## 📚 Recursos Adicionais

- Python venv: https://docs.python.org/3/library/venv.html
- Homebrew: https://brew.sh/
- FFmpeg: https://ffmpeg.org/
- PyInstaller: https://pyinstaller.org/

---

**Última atualização**: 2026-06-12