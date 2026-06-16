# 🚀 QUICK START - WAV Audio Validator

## Uso Mais Simples (Recomendado)

### 1️⃣ Coloque seus arquivos WAV na pasta `input`

```
wav_validator/
  └── input/
      ├── audio1.wav
      ├── audio2.wav
      └── audio3.wav
```

### 2️⃣ Execute o processador

**Duplo clique em:** `process.bat`

ou no terminal:
```bash
process.bat
```

### 3️⃣ Veja os resultados

- **No terminal**: Resultados aparecem na tela em tempo real
- **Nos logs**: Arquivos `.txt` salvos na pasta `output`

```
wav_validator/
  └── output/
      ├── audio1_20260611_180000_validation.txt
      ├── audio2_20260611_180015_validation.txt
      └── audio3_20260611_180030_validation.txt
```

---

## Exemplo de Saída no Terminal

```
======================================================================
WAV AUDIO VALIDATOR - BATCH PROCESSOR
======================================================================

📂 Input folder:  C:\wav_validator\input
📂 Output folder: C:\wav_validator\output

🔍 Found 3 WAV file(s) to process

Press Enter to start validation...

Processing 1/3: audio1.wav
⏳ Analyzing...

======================================================================
📁 FILE: audio1.wav
======================================================================
⏱️  Duration: 3600.00 seconds

Channels:            ✅ PASS (2 channels)
Sample Rate:         ✅ PASS (48000 Hz)
Bit Depth:           ✅ PASS (24-bit)
Integrated Loudness: ✅ PASS (-17.1 LUFS)
True Peak:           ✅ PASS (-1.2 dBTP)
Loudness Range:      8.3 LU

🎉 RESULT: ✅ PASS
======================================================================
📄 Log saved: audio1_20260611_180000_validation.txt

[... continua para os outros arquivos ...]

======================================================================
BATCH PROCESSING COMPLETE
======================================================================

SUMMARY:
----------------------------------------------------------------------
✅ audio1.wav                              PASS
✅ audio2.wav                              PASS
❌ audio3.wav                              FAIL
----------------------------------------------------------------------
Total files:  3
✅ Passed:    2
❌ Failed:    1
⚠️  Errors:    0

📂 All logs saved to: C:\wav_validator\output
======================================================================

Press Enter to exit...
```

---

## Exemplo de Log Salvo (output/audio1_20260611_180000_validation.txt)

```
======================================================================
WAV AUDIO VALIDATOR - VALIDATION REPORT
======================================================================
Generated: 2026-06-11 18:00:00
======================================================================

File: audio1.wav
Duration: 3600.00 seconds

VALIDATION RESULTS:
----------------------------------------------------------------------
Channels:            PASS (2 channels)
Sample Rate:         PASS (48000 Hz)
Bit Depth:           PASS (24-bit)
Integrated Loudness: PASS (-17.1 LUFS)
True Peak:           PASS (-1.2 dBTP)
Loudness Range:      8.3 LU (informational)
----------------------------------------------------------------------

======================================================================
FINAL RESULT: PASS
======================================================================

VALIDATION CRITERIA:
----------------------------------------------------------------------
Channels:            Stereo (2 channels)
Sample Rate:         48000 Hz
Bit Depth:           24-bit PCM
Integrated Loudness: -17.0 LUFS (±0.5 LU)
True Peak:           ≤ -1.0 dBTP
----------------------------------------------------------------------
```

---

## Pré-requisitos

### Instalar Python
1. Download: https://www.python.org/downloads/
2. Instalar versão 3.8 ou superior
3. ✅ Marcar "Add Python to PATH" durante instalação

### Instalar FFmpeg
1. Download: https://ffmpeg.org/download.html
2. Extrair para `C:\ffmpeg`
3. Adicionar `C:\ffmpeg\bin` ao PATH do sistema

### Instalar Dependências Python
```bash
cd wav_validator
pip install -r requirements.txt
```

---

## Outras Formas de Usar

### Validar um arquivo específico
```bash
validate.bat "C:\path\to\audio.wav"
```

### Usar Python diretamente
```bash
cd src
python batch_validator.py
```

### Interface Gráfica (GUI)
```bash
run.bat
```

---

## Estrutura do Projeto

```
wav_validator/
├── input/              ← Coloque seus arquivos WAV aqui
├── output/             ← Logs são salvos aqui automaticamente
├── process.bat         ← Execute este arquivo! ⭐
├── validate.bat        ← Para validar arquivo específico
├── run.bat             ← Para abrir interface gráfica
└── src/
    ├── batch_validator.py  ← Processador em lote
    ├── cli.py              ← Validador CLI
    ├── gui.py              ← Interface gráfica
    └── audio_validator.py  ← Lógica de validação
```

---

## Solução de Problemas

### "Python não encontrado"
- Instale Python 3.8+
- Adicione ao PATH
- Reinicie o terminal

### "FFmpeg não encontrado"
- Instale FFmpeg
- Adicione ao PATH
- Reinicie o terminal
- Teste: `ffmpeg -version`

### "Nenhum arquivo WAV encontrado"
- Verifique se os arquivos estão na pasta `input`
- Verifique se têm extensão `.wav`

---

## Dicas

✅ **Organize seus arquivos**: Use nomes descritivos para os arquivos WAV

✅ **Mantenha os logs**: Os logs na pasta `output` são úteis para histórico

✅ **Processe em lotes**: Coloque vários arquivos na pasta `input` de uma vez

✅ **Verifique os critérios**: Todos os parâmetros estão documentados nos logs

---

## Suporte

📖 Documentação completa: `README.md`
🔧 Instalação detalhada: `INSTALL.md`
💡 Exemplos de uso: `USAGE_EXAMPLES.md`
📋 Resumo do projeto: `PROJECT_SUMMARY.md`

---

**Pronto para começar? Coloque seus arquivos WAV na pasta `input` e execute `process.bat`!** 🎉