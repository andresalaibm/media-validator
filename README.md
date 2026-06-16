# 🎬 Media Validator

Uma aplicação desktop moderna para validar arquivos de áudio (WAV, MP3) e vídeo (MOV, MP4) contra especificações técnicas para aprovação de publicação.

## ✨ Características

- ✅ **Validação Completa**: Valida canais, taxa de amostragem, profundidade de bits, loudness (LUFS) e true peak (dBTP)
- 🎥 **Suporte a Vídeo**: Extrai e valida áudio de arquivos MOV e MP4
- 🎵 **Suporte a Áudio**: Valida arquivos WAV e MP3
- 🎯 **Conformidade ITU-R BS.1770 / EBU R128**: Medição de loudness padrão da indústria
- 🖱️ **Interface Drag & Drop**: Interface moderna e intuitiva
- 📊 **Processamento em Lote**: Valide múltiplos arquivos de uma vez
- 📁 **Exportação de Resultados**: Exporte relatórios para CSV ou JSON
- 🎨 **Feedback Visual**: Indicadores claros de PASS/FAIL com código de cores
- ⚙️ **Tolerância Configurável**: Ajuste a tolerância de loudness via arquivo de configuração
- 💻 **Multi-plataforma**: Funciona em macOS e Windows

## 📋 Critérios de Validação

| Parâmetro | Valor Requerido | Tolerância |
|-----------|----------------|-----------|
| Canais | Estéreo (2) | Exato |
| Taxa de Amostragem | 48000 Hz | Exato |
| Profundidade de Bits | 24-bit PCM | Exato |
| Integrated Loudness | -17.0 LUFS | ±0.5 LU (configurável) |
| True Peak | ≤ -1.0 dBTP | Limite máximo |

## 🎯 Formatos Suportados

### Áudio
- **WAV** - Validação direta do arquivo
- **MP3** - Validação direta do arquivo

### Vídeo
- **MOV** - Extrai áudio e valida
- **MP4** - Extrai áudio e valida

> **Nota**: Para arquivos de vídeo, o áudio é extraído automaticamente e convertido para WAV 24-bit 48kHz estéreo antes da validação.

## 📦 Pré-requisitos

### 1. Python
- Python 3.8 ou superior
- Download: https://www.python.org/downloads/
- **macOS**: Recomendado instalar via Homebrew com suporte a tkinter:
  ```bash
  brew install python-tk@3.14
  ```

### 2. FFmpeg
FFmpeg é **obrigatório** para análise de áudio/vídeo e deve ser instalado separadamente.

**Instalação no macOS:**
```bash
brew install ffmpeg
```

**Instalação no Windows:**
1. Download do FFmpeg: https://ffmpeg.org/download.html
2. Extraia para uma pasta (ex: `C:\ffmpeg`)
3. Adicione ao PATH do sistema:
   - Abra Propriedades do Sistema → Avançado → Variáveis de Ambiente
   - Em "Variáveis do sistema", encontre e edite "Path"
   - Adicione o caminho para a pasta `bin` do FFmpeg (ex: `C:\ffmpeg\bin`)
   - Clique em OK para salvar

**Verificar Instalação:**
```bash
ffmpeg -version
ffprobe -version
```

### 🔍 Detecção Automática de FFmpeg (v2.0.1+)

O Media Validator agora detecta automaticamente o FFmpeg em localizações comuns do macOS:

- `/opt/homebrew/bin/` (Apple Silicon - M1/M2/M3)
- `/usr/local/bin/` (Intel Mac)
- `/usr/bin/` (Sistema)
- Diretórios no PATH do ambiente

**Benefícios:**
- ✅ Funciona imediatamente após instalação via Homebrew
- ✅ Não requer configuração manual de PATH
- ✅ Compatível com Macs Intel e Apple Silicon
- ✅ Mensagens de erro claras se FFmpeg não for encontrado

**Instalação Customizada:**
Se você instalou o FFmpeg em um local diferente, crie um symlink:
```bash
sudo ln -s /caminho/para/seu/ffmpeg /usr/local/bin/ffmpeg
sudo ln -s /caminho/para/seu/ffprobe /usr/local/bin/ffprobe
```

## 🚀 Instalação

### ⚠️ IMPORTANTE para macOS
O Python do Homebrew requer ambiente virtual (venv). Use o script automatizado:

```bash
cd media_validator
./setup_and_build_mac.sh
```

Ou siga os passos manuais abaixo.

### Opção 1: Executar do Código Fonte

1. **Clone ou baixe este repositório**

2. **Crie um ambiente virtual (OBRIGATÓRIO no macOS):**
```bash
cd media_validator
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# ou
venv\Scripts\activate  # Windows
```

3. **Instale as dependências Python:**
```bash
pip install -r requirements.txt
```

4. **Execute a aplicação:**
```bash
cd src
python gui.py
```

**Nota**: Sempre ative o venv antes de executar: `source venv/bin/activate`

### Opção 2: Construir Executável

#### Para macOS (Recomendado - Setup Completo):
```bash
./setup_and_build_mac.sh
```
Este script cria o venv, instala dependências e constrói o app automaticamente.

#### Para macOS (Manual):
```bash
# Criar e ativar venv
python3 -m venv venv
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Construir
pyinstaller media_validator.spec
```
Isso criará `MediaValidator.app` na pasta `dist/`

#### Para Windows:
```bash
build_windows.bat
```
Isso criará `MediaValidator.exe` na pasta `dist/`

## 💡 Como Usar

### Iniciando a Aplicação

**Do Código Fonte (com venv):**
```bash
cd media_validator
source venv/bin/activate  # Ativar venv primeiro!
cd src
python gui.py
```

**Do Executável:**
- **macOS**: Clique duas vezes em `MediaValidator.app`
- **Windows**: Clique duas vezes em `MediaValidator.exe`

### Validando Arquivos

**Método 1: Drag and Drop**
1. Arraste um ou mais arquivos de mídia para a zona de drop
2. Aguarde a validação ser concluída
3. Revise os resultados no painel de resultados

**Método 2: Seleção de Arquivo**
1. Clique no botão "📂 Select Media File(s)"
2. Escolha um ou mais arquivos
3. Aguarde a validação ser concluída
4. Revise os resultados no painel de resultados

### Entendendo os Resultados

Cada arquivo é validado contra todos os critérios:

```
File: Episode_01.mov
Type: MOV (video - audio extracted)
Duration: 1234.56 seconds

Channels: PASS (2 channels)
Sample Rate: PASS (48000 Hz)
Bit Depth: PASS (24-bit)
Integrated Loudness: PASS (-17.2 LUFS)
True Peak: PASS (-1.3 dBTP)
Loudness Range: 8.5 LU

FINAL RESULT: PASS
```

- **Verde PASS**: Parâmetro atende aos requisitos
- **Vermelho FAIL**: Parâmetro não atende aos requisitos
- **FINAL RESULT**: Status geral da validação

### Exportando Resultados

**Exportação CSV:**
1. Clique no botão "💾 Export CSV"
2. Escolha o local para salvar
3. Abra no Excel ou qualquer aplicação de planilha

**Exportação JSON:**
1. Clique no botão "📄 Export JSON"
2. Escolha o local para salvar
3. Use para processamento automatizado ou integração

## ⚙️ Configuração

Edite `config.json` para personalizar os parâmetros de validação:

```json
{
  "validation_criteria": {
    "channels": 2,
    "sample_rate": 48000,
    "bit_depth": 24,
    "target_loudness": -17.0,
    "loudness_tolerance": 0.5,
    "max_true_peak": -1.0
  }
}
```

**Parâmetros Ajustáveis:**
- `loudness_tolerance`: Tolerância para integrated loudness em LU (padrão: 0.5)
- `target_loudness`: Target integrated loudness em LUFS (padrão: -17.0)
- `max_true_peak`: True peak máximo permitido em dBTP (padrão: -1.0)

## 📁 Estrutura do Projeto

```
media_validator/
├── src/
│   ├── audio_validator.py    # Lógica de validação principal
│   └── gui.py                 # Aplicação GUI
├── assets/                    # Assets da aplicação
├── exports/                   # Diretório padrão de exportação
├── config.json               # Arquivo de configuração
├── requirements.txt          # Dependências Python
├── media_validator.spec      # Configuração PyInstaller
├── build_mac.sh             # Script de build para macOS
├── build_windows.bat        # Script de build para Windows
└── README.md                # Este arquivo
```

## 🔧 Solução de Problemas

### ⚠️ macOS: "ModuleNotFoundError: No module named '_tkinter'"
**Solução:**
```bash
brew install python-tk@3.14
cd media_validator
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Veja [TROUBLESHOOTING_MAC.md](TROUBLESHOOTING_MAC.md) para mais detalhes.

### ⚠️ macOS: "externally-managed-environment"
**Solução:** SEMPRE use ambiente virtual (venv):
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Erro "FFmpeg not found"
- Certifique-se de que o FFmpeg está instalado e adicionado ao PATH do sistema
- macOS: `brew install ffmpeg`
- Reinicie a aplicação após instalar o FFmpeg
- Verifique a instalação: `ffmpeg -version` no terminal/prompt

### Erro "Import tkinterdnd2 could not be resolved"
- Ative o venv: `source venv/bin/activate`
- Instale as dependências: `pip install -r requirements.txt`
- Certifique-se de estar usando o ambiente Python correto

### Erro "pyinstaller: command not found"
- Ative o venv: `source venv/bin/activate`
- Instale: `pip install pyinstaller`

### Validação Demora Muito
- Arquivos grandes levam mais tempo para analisar (cálculo de loudness é intensivo em CPU)
- A barra de progresso mostra o status atual
- Considere validar arquivos em lotes menores

### Detecção Incorreta de Bit Depth
- A aplicação lê o bit depth diretamente dos headers dos arquivos
- Certifique-se de que os arquivos são verdadeiramente 24-bit PCM, não convertidos de outros formatos
- Alguns DAWs podem exportar 32-bit float como 24-bit; estes falharão na validação

### Arquivos de Vídeo Não Validam
- Certifique-se de que o FFmpeg está instalado corretamente
- Verifique se o arquivo de vídeo contém uma trilha de áudio
- Formatos suportados: MOV e MP4

## 🎓 Detalhes Técnicos

### Medição de Loudness
- Usa o filtro `loudnorm` do FFmpeg
- Implementa o padrão ITU-R BS.1770-4 / EBU R128
- Calcula:
  - Integrated Loudness (I): Loudness geral em LUFS
  - True Peak (TP): Pico máximo de amostra em dBTP
  - Loudness Range (LRA): Faixa dinâmica em LU

### Extração de Áudio de Vídeo
- Extrai áudio para arquivo WAV temporário
- Converte para: 24-bit PCM, 48kHz, Estéreo
- Remove arquivo temporário após validação

### Detecção de Bit Depth
- Lê o header do arquivo WAV diretamente usando o módulo `wave` do Python
- Valida o bit depth real, não o formato do container
- Rejeita 32-bit float e outros formatos não-PCM

## 🏗️ Construindo para Distribuição

### Executável de Arquivo Único

Para criar um executável de arquivo único, edite `media_validator.spec` e defina `onefile=True`:

```python
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='MediaValidator',
    onefile=True,  # Arquivo único
    ...
)
```

Então construa:
```bash
pyinstaller media_validator.spec
```

### Distribuição em Diretório

Para inicialização mais rápida, use o modo de diretório (padrão):
```bash
pyinstaller media_validator.spec
```

Distribua toda a pasta `dist/MediaValidator` ou `dist/MediaValidator.app`.

## 📝 Licença

Este projeto é fornecido como está para fins de validação de áudio/vídeo.

## 🆘 Suporte

Para problemas ou dúvidas:
1. Verifique a seção de Solução de Problemas
2. Verifique a instalação do FFmpeg
3. Certifique-se de que todas as dependências estão instaladas
4. Verifique se os arquivos de mídia são válidos e não estão corrompidos

## 📊 Histórico de Versões

- **v2.0.1** (2026-06-15)
  - 🔧 **CORREÇÃO CRÍTICA**: Detecção automática de FFmpeg em localizações comuns do macOS
  - ✅ Aplicação `.app` agora encontra FFmpeg instalado via Homebrew automaticamente
  - ✅ Suporte para Apple Silicon (M1/M2/M3) e Intel Mac
  - ✅ Não requer mais configuração manual de PATH
  - 📚 Documentação atualizada com informações de detecção automática

- **v2.0.0** (2026-06-12)
  - ✨ Adicionado suporte para arquivos de vídeo (MOV, MP4)
  - ✨ Adicionado suporte para arquivos MP3
  - 🎨 Interface GUI modernizada
  - 🚀 Scripts de build para Mac e Windows
  - 📦 Extração automática de áudio de vídeos
  - 🔧 Melhorias na experiência do usuário

- **v1.0.0** (2026-06-11)
  - 🎉 Lançamento inicial
  - ✅ Validação de arquivos WAV
  - 📊 Processamento em lote
  - 📁 Exportação CSV/JSON
  - 🖱️ Interface drag-and-drop

## 🙏 Créditos

- FFmpeg: https://ffmpeg.org/
- Python: https://www.python.org/
- tkinterdnd2: https://github.com/pmgagne/tkinterdnd2

---

**Made with ❤️ by Bob**