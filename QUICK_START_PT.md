# 🚀 Guia Rápido - Media Validator

## ⚠️ IMPORTANTE - macOS

O Python do Homebrew requer ambiente virtual. Use o script automatizado:

```bash
cd media_validator
./setup_and_build_mac.sh
```

Ou siga os passos abaixo.

## Instalação Rápida

### 1. Instale Dependências do Sistema

**macOS:**
```bash
# FFmpeg (obrigatório)
brew install ffmpeg

# Python com tkinter (recomendado)
brew install python-tk@3.14
```

**Windows:**
- Baixe FFmpeg: https://ffmpeg.org/download.html
- Extraia e adicione ao PATH do sistema

### 2. Crie Ambiente Virtual (OBRIGATÓRIO no macOS)

```bash
cd media_validator
python3 -m venv venv

# Ativar venv
source venv/bin/activate  # macOS/Linux
# ou
venv\Scripts\activate  # Windows
```

### 3. Instale as Dependências Python

```bash
pip install -r requirements.txt
```

### 4. Execute a Aplicação

```bash
cd src
python gui.py
```

**Lembre-se**: Sempre ative o venv antes: `source venv/bin/activate`

## 🎯 Uso Rápido

1. **Arraste e solte** seus arquivos de mídia (WAV, MP3, MOV, MP4) na área azul
2. **Aguarde** a validação ser concluída
3. **Veja os resultados** no painel abaixo
4. **Exporte** para CSV ou JSON se necessário

## 📦 Criar Executável

**macOS (Recomendado - Automático):**
```bash
./setup_and_build_mac.sh
```

**macOS (Manual):**
```bash
source venv/bin/activate
pyinstaller media_validator.spec
```
Resultado: `dist/MediaValidator.app`

**Windows:**
```bash
build_windows.bat
```
Resultado: `dist/MediaValidator.exe`

## ✅ O que é Validado

- ✓ Canais: Estéreo (2)
- ✓ Taxa de Amostragem: 48000 Hz
- ✓ Profundidade de Bits: 24-bit
- ✓ Loudness: -17.0 LUFS (±0.5)
- ✓ True Peak: ≤ -1.0 dBTP

## 🎥 Arquivos de Vídeo

Para arquivos MOV e MP4, o áudio é **automaticamente extraído** e validado.

## 💡 Dicas

- Valide múltiplos arquivos de uma vez
- Use drag & drop para facilidade
- Exporte resultados para compartilhar
- Configure tolerâncias em `config.json`

## ⚠️ Problemas Comuns

**macOS: "ModuleNotFoundError: No module named '_tkinter'"**
→ Instale: `brew install python-tk@3.14`
→ Recrie venv: `rm -rf venv && python3 -m venv venv`

**macOS: "externally-managed-environment"**
→ SEMPRE use venv: `python3 -m venv venv && source venv/bin/activate`

**"FFmpeg not found"**
→ macOS: `brew install ffmpeg`
→ Windows: Baixe e adicione ao PATH

**"pyinstaller: command not found"**
→ Ative venv e instale: `source venv/bin/activate && pip install pyinstaller`

**Validação lenta**
→ Normal para arquivos grandes (cálculo de loudness é intensivo)

**Vídeo não valida**
→ Certifique-se que o vídeo tem trilha de áudio

## 📚 Documentação Completa

- [README.md](README.md) - Documentação completa
- [TROUBLESHOOTING_MAC.md](TROUBLESHOOTING_MAC.md) - Solução de problemas macOS

## 💡 Dica Importante

**Sempre ative o ambiente virtual antes de usar:**
```bash
cd media_validator
source venv/bin/activate  # macOS/Linux
```

---

Para mais detalhes, veja o [README.md](README.md) completo.