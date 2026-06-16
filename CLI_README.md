# WAV Audio Validator - CLI (Linha de Comando)

Versão simplificada para uso em terminal/linha de comando.

## 🚀 Uso Rápido

### Opção 1: Usando o script validate.bat (Windows)

```bash
validate.bat audio.wav
```

### Opção 2: Usando Python diretamente

```bash
cd src
python cli.py audio.wav
```

## 📋 Exemplos de Uso

### Validar um arquivo
```bash
validate.bat "C:\path\to\audio.wav"
```

### Validar e exportar para JSON
```bash
cd src
python cli.py audio.wav --export resultado.json
```

### Validar e exportar para CSV
```bash
cd src
python cli.py audio.wav --export resultado.csv
```

### Saída apenas PASS/FAIL (modo silencioso)
```bash
cd src
python cli.py audio.wav --quiet
```

### Saída em formato JSON
```bash
cd src
python cli.py audio.wav --json
```

### Ajustar tolerância de loudness
```bash
cd src
python cli.py audio.wav --tolerance 1.0
```

## 📊 Exemplo de Saída

```
======================================================================
WAV AUDIO VALIDATOR - CLI
======================================================================

🔍 Analyzing: podcast_episode_01.wav
⏳ Please wait...

📁 File: podcast_episode_01.wav
⏱️  Duration: 3600.00 seconds

VALIDATION RESULTS:
----------------------------------------------------------------------
Channels:            ✅ PASS (2 channels)
Sample Rate:         ✅ PASS (48000 Hz)
Bit Depth:           ✅ PASS (24-bit)
Integrated Loudness: ✅ PASS (-17.1 LUFS)
True Peak:           ✅ PASS (-1.2 dBTP)
Loudness Range:      8.3 LU (informational)
----------------------------------------------------------------------

🎉 FINAL RESULT: ✅ PASS - File approved for publication!
```

## 🔧 Instalação

### 1. Instalar Python
- Download: https://www.python.org/downloads/
- Versão 3.8 ou superior

### 2. Instalar FFmpeg
- Download: https://ffmpeg.org/download.html
- Adicionar ao PATH do sistema

### 3. Instalar dependências Python
```bash
cd wav_validator
pip install -r requirements.txt
```

## 📖 Opções Disponíveis

```
python cli.py <arquivo.wav> [opções]

Opções:
  --json              Saída em formato JSON
  --export FILE       Exportar para CSV ou JSON
  --tolerance NUM     Tolerância de loudness em LU (padrão: 0.5)
  --quiet             Saída mínima (apenas PASS/FAIL)
  -h, --help          Mostrar ajuda
```

## 🎯 Códigos de Saída

- `0` = PASS (arquivo aprovado)
- `1` = FAIL (arquivo reprovado ou erro)

Útil para scripts e automação:

```bash
validate.bat audio.wav
if %ERRORLEVEL% EQU 0 (
    echo Arquivo aprovado!
) else (
    echo Arquivo reprovado!
)
```

## 🔄 Validação em Lote

### Windows (PowerShell)
```powershell
Get-ChildItem *.wav | ForEach-Object {
    python src/cli.py $_.FullName
}
```

### Windows (Batch)
```batch
for %%f in (*.wav) do (
    validate.bat "%%f"
)
```

## 📝 Critérios de Validação

| Parâmetro | Valor Requerido | Tolerância |
|-----------|----------------|------------|
| Canais | Stereo (2) | Exato |
| Sample Rate | 48000 Hz | Exato |
| Bit Depth | 24-bit PCM | Exato |
| Integrated Loudness | -17.0 LUFS | ±0.5 LU |
| True Peak | ≤ -1.0 dBTP | Máximo |

## ⚠️ Solução de Problemas

### "Python não encontrado"
```
Instale Python e adicione ao PATH
```

### "FFmpeg não encontrado"
```
Instale FFmpeg e adicione ao PATH
Verifique: ffmpeg -version
```

### "Arquivo não encontrado"
```
Verifique o caminho do arquivo
Use aspas para caminhos com espaços
```

## 🆚 CLI vs GUI

**Use CLI quando:**
- Precisa de automação/scripts
- Validação em lote via terminal
- Integração com pipelines
- Ambiente sem interface gráfica

**Use GUI quando:**
- Preferir interface visual
- Drag-and-drop de arquivos
- Validação interativa
- Visualização detalhada

## 📦 Arquivos

- `src/cli.py` - Script principal CLI
- `validate.bat` - Script de atalho Windows
- `src/audio_validator.py` - Lógica de validação (compartilhada)

## 🔗 Links Úteis

- Documentação completa: `README.md`
- Instalação: `INSTALL.md`
- Exemplos: `USAGE_EXAMPLES.md`
- Interface gráfica: `src/gui.py`