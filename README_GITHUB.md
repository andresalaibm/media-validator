# 🎬 Media Validator

> **IBM Internal Tool** - Ferramenta de produtividade para validação de arquivos de áudio e vídeo

Uma aplicação desktop moderna para validar arquivos de áudio (WAV, MP3) e vídeo (MOV, MP4) contra especificações técnicas para aprovação de publicação.

## 🎯 Propósito

Esta ferramenta foi desenvolvida para automatizar o processo de validação de mídia, garantindo que todos os arquivos atendam aos padrões técnicos antes da publicação.

## ✨ Características Principais

- ✅ **Validação Completa**: Canais, taxa de amostragem, profundidade de bits, loudness (LUFS) e true peak (dBTP)
- 🎥 **Suporte a Vídeo**: Extrai e valida áudio de arquivos MOV e MP4
- 🎵 **Suporte a Áudio**: Valida arquivos WAV e MP3
- 🎯 **Conformidade ITU-R BS.1770 / EBU R128**: Medição de loudness padrão da indústria
- 🖱️ **Interface Drag & Drop**: Interface moderna e intuitiva
- 📊 **Processamento em Lote**: Valide múltiplos arquivos de uma vez
- 📁 **Exportação de Resultados**: Exporte relatórios para CSV ou JSON
- 💻 **Multi-plataforma**: Funciona em macOS e Windows

## 📋 Critérios de Validação

| Parâmetro | Valor Requerido | Tolerância |
|-----------|----------------|-----------|
| Canais | Estéreo (2) | Exato |
| Taxa de Amostragem | 48000 Hz | Exato |
| Profundidade de Bits | 24-bit PCM | Exato |
| Integrated Loudness | -17.0 LUFS | ±0.5 LU (configurável) |
| True Peak | ≤ -1.0 dBTP | Limite máximo |

## 🚀 Quick Start

### Pré-requisitos

1. **Python 3.8+** instalado
2. **FFmpeg** instalado e no PATH do sistema
   - macOS: `brew install ffmpeg`
   - Windows: [Download FFmpeg](https://ffmpeg.org/download.html)

### Instalação

```bash
# Clone o repositório
git clone <repository-url>
cd media_validator

# Crie ambiente virtual
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# ou
venv\Scripts\activate  # Windows

# Instale dependências
pip install -r requirements.txt

# Execute a aplicação
cd src
python gui.py
```

### Build de Executável

**macOS:**
```bash
./setup_and_build_mac.sh
```

**Windows:**
```bash
build_windows.bat
```

## 📖 Documentação Completa

Para documentação detalhada, consulte:
- [README.md](README.md) - Documentação completa
- [QUICK_START.md](QUICK_START.md) - Guia rápido em inglês
- [QUICK_START_PT.md](QUICK_START_PT.md) - Guia rápido em português
- [TROUBLESHOOTING_MAC.md](TROUBLESHOOTING_MAC.md) - Solução de problemas macOS

## 🔧 Configuração

Edite `config.json` para personalizar os parâmetros de validação:

```json
{
  "validation_criteria": {
    "target_loudness": -17.0,
    "loudness_tolerance": 0.5,
    "max_true_peak": -1.0
  }
}
```

## 📊 Uso

1. **Arraste e solte** arquivos de mídia na interface
2. **Aguarde** a validação ser concluída
3. **Revise** os resultados (PASS/FAIL)
4. **Exporte** relatórios em CSV ou JSON

## 🤝 Contribuindo

Este é um projeto interno da IBM. Para contribuir:

1. Crie uma branch para sua feature: `git checkout -b feature/nova-funcionalidade`
2. Commit suas mudanças: `git commit -m 'Adiciona nova funcionalidade'`
3. Push para a branch: `git push origin feature/nova-funcionalidade`
4. Abra um Pull Request

## 📝 Changelog

### v2.0.1 (2026-06-15)
- 🔧 Detecção automática de FFmpeg em localizações comuns do macOS
- ✅ Suporte para Apple Silicon (M1/M2/M3) e Intel Mac

### v2.0.0 (2026-06-12)
- ✨ Suporte para arquivos de vídeo (MOV, MP4)
- ✨ Suporte para arquivos MP3
- 🎨 Interface GUI modernizada

### v1.0.0 (2026-06-11)
- 🎉 Lançamento inicial

## 🆘 Suporte

Para problemas ou dúvidas:
1. Verifique a [documentação completa](README.md)
2. Consulte [TROUBLESHOOTING_MAC.md](TROUBLESHOOTING_MAC.md)
3. Abra uma issue neste repositório

## 📄 Licença

IBM Internal Use Only - Proprietary

---

**Desenvolvido para IBM** | Ferramenta de Produtividade Interna