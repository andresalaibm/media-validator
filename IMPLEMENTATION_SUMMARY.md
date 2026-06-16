# 📋 Resumo Executivo - Correção FFmpeg PATH

## 🎯 Objetivo

Corrigir o problema onde o Media Validator empacotado como `.app` (DMG) não consegue encontrar o FFmpeg instalado via Homebrew.

## ❌ Problema Atual

**Erro apresentado:**
```
Failed to start application:
FFmpeg not found. Please install FFmpeg and add it to PATH.
```

**Causa raiz:**
- O bundle `.app` não herda o PATH do usuário
- O código usa chamadas diretas como `'ffmpeg'` sem caminho completo
- Homebrew instala em `/opt/homebrew/bin/` ou `/usr/local/bin/` que não estão no PATH do bundle

## ✅ Solução

### Mudanças Necessárias

**1 arquivo modificado:** [`src/audio_validator.py`](media_validator/src/audio_validator.py)

**Mudanças:**
1. ✨ Adicionar função `_find_ffmpeg_path()` que busca FFmpeg em localizações comuns
2. 🔧 Modificar `__init__()` para detectar e armazenar caminhos do FFmpeg
3. 🔄 Atualizar `_check_ffmpeg_availability()` para usar caminhos armazenados
4. 🎯 Substituir 7 chamadas de `'ffmpeg'`/`'ffprobe'` por `self.ffmpeg_path`/`self.ffprobe_path`

### Localizações de Busca (em ordem)

1. `/opt/homebrew/bin/` - Apple Silicon (M1/M2/M3)
2. `/usr/local/bin/` - Intel Mac
3. `/usr/bin/` - Sistema
4. Diretórios no PATH do ambiente

### Benefícios

- ✅ Funciona em Macs Intel e Apple Silicon
- ✅ Detecta automaticamente FFmpeg instalado via Homebrew
- ✅ Suporta instalações customizadas via PATH
- ✅ Mensagens de erro claras e informativas
- ✅ Sem necessidade de configuração manual
- ✅ Mantém compatibilidade com código existente

## 📊 Impacto

| Aspecto | Detalhes |
|---------|----------|
| **Arquivos modificados** | 1 arquivo (`src/audio_validator.py`) |
| **Linhas adicionadas** | ~60 linhas (nova função) |
| **Linhas modificadas** | ~15 linhas (chamadas subprocess) |
| **Compatibilidade** | ✅ Mantida |
| **Breaking changes** | ❌ Nenhum |
| **Tempo estimado** | 30-45 minutos |

## 🔄 Processo de Implementação

### Fase 1: Desenvolvimento (15 min)
```bash
cd media_validator
source venv/bin/activate
# Editar src/audio_validator.py conforme FFMPEG_PATH_FIX_PLAN.md
```

### Fase 2: Teste Local (10 min)
```bash
cd src
python gui.py
# Testar validação de arquivos WAV, MP3, MOV, MP4
```

### Fase 3: Build e Teste (15 min)
```bash
cd ..
rm -rf build dist
pyinstaller media_validator.spec
open dist/MediaValidator.app
# Testar aplicação empacotada
```

### Fase 4: Criar DMG (5 min)
```bash
./create_dmg.sh
# Testar instalação do DMG
```

## 📝 Checklist de Implementação

### Código
- [ ] Adicionar função `_find_ffmpeg_path()` 
- [ ] Modificar `__init__()` 
- [ ] Atualizar `_check_ffmpeg_availability()` 
- [ ] Substituir chamada linha 99 (`_extract_audio_from_video`)
- [ ] Substituir chamada linha 263 (`_get_duration`)
- [ ] Substituir chamada linha 276 (`_get_channels`)
- [ ] Substituir chamada linha 290 (`_get_sample_rate`)
- [ ] Substituir chamada linha 316 (`_get_bit_depth` - 1ª)
- [ ] Substituir chamada linha 331 (`_get_bit_depth` - 2ª)
- [ ] Substituir chamada linha 348 (`_calculate_loudness`)

### Testes
- [ ] Teste local: `python gui.py` funciona
- [ ] Teste local: Validação de WAV funciona
- [ ] Teste local: Validação de MP3 funciona
- [ ] Teste local: Validação de MOV/MP4 funciona
- [ ] Build: PyInstaller completa sem erros
- [ ] Build: `.app` abre sem erros
- [ ] Build: `.app` valida arquivos corretamente
- [ ] DMG: Criação bem-sucedida
- [ ] DMG: Instalação funciona
- [ ] DMG: App instalado valida arquivos

### Documentação
- [ ] Atualizar README.md com seção de detecção
- [ ] Atualizar TROUBLESHOOTING_MAC.md
- [ ] Commit das mudanças
- [ ] Tag de versão (v2.0.1)

## 🎓 Documentação Criada

1. **[FFMPEG_PATH_FIX_PLAN.md](FFMPEG_PATH_FIX_PLAN.md)** - Plano detalhado com código completo
2. **[FFMPEG_DETECTION_FLOW.md](FFMPEG_DETECTION_FLOW.md)** - Diagramas de fluxo e visualizações
3. **[IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)** - Este resumo executivo

## 🚀 Próximos Passos

### Opção A: Implementar Agora (Recomendado)
Mudar para o modo **Code** para implementar as mudanças:
```
/mode code
```

### Opção B: Revisar Plano
Revisar os documentos criados e fazer ajustes se necessário.

### Opção C: Implementação Manual
Seguir o plano detalhado em `FFMPEG_PATH_FIX_PLAN.md` manualmente.

## 💡 Recomendação

**Recomendo prosseguir com a Opção A** - mudar para o modo Code e implementar as mudanças automaticamente. O plano está completo e bem documentado, e a implementação é direta.

Após a implementação, você poderá:
1. Testar localmente
2. Construir o executável
3. Criar o DMG
4. Distribuir a versão corrigida

## 📞 Suporte

Se tiver dúvidas durante a implementação:
- Consulte `FFMPEG_PATH_FIX_PLAN.md` para detalhes técnicos
- Consulte `FFMPEG_DETECTION_FLOW.md` para visualizações
- Todos os diagramas Mermaid podem ser visualizados no VS Code

---

**Criado por:** Bob (Plan Mode)  
**Data:** 2026-06-15  
**Status:** ✅ Plano completo - Pronto para implementação