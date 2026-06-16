# 🔧 Plano de Correção: FFmpeg PATH no DMG

## 📋 Problema Identificado

Quando o Media Validator é empacotado como `.app` (DMG), ele não consegue encontrar o FFmpeg porque:

1. A aplicação `.app` não herda o PATH do usuário
2. O código atual usa chamadas diretas como `'ffmpeg'` e `'ffprobe'`
3. O Homebrew instala FFmpeg em localizações específicas que não estão no PATH padrão do bundle

**Erro apresentado:**
```
Failed to start application:
FFmpeg not found. Please install FFmpeg and add it to PATH.
```

## 🎯 Solução Proposta

### 1. Criar Função de Detecção de FFmpeg

Adicionar uma função que busca FFmpeg em localizações comuns do macOS:

```python
def _find_ffmpeg_path(self) -> tuple[str, str]:
    """
    Find FFmpeg and FFprobe executables in common macOS locations.
    
    Returns:
        Tuple of (ffmpeg_path, ffprobe_path)
    
    Raises:
        RuntimeError if FFmpeg is not found
    """
    # Common locations where Homebrew installs FFmpeg
    common_paths = [
        '/opt/homebrew/bin',      # Apple Silicon (M1/M2/M3)
        '/usr/local/bin',         # Intel Mac
        '/usr/bin',               # System default
    ]
    
    # Also check PATH environment variable
    path_dirs = os.environ.get('PATH', '').split(':')
    search_paths = common_paths + path_dirs
    
    ffmpeg_path = None
    ffprobe_path = None
    
    for directory in search_paths:
        if not directory or not os.path.isdir(directory):
            continue
            
        # Check for ffmpeg
        ffmpeg_candidate = os.path.join(directory, 'ffmpeg')
        if os.path.isfile(ffmpeg_candidate) and os.access(ffmpeg_candidate, os.X_OK):
            ffmpeg_path = ffmpeg_candidate
            
        # Check for ffprobe
        ffprobe_candidate = os.path.join(directory, 'ffprobe')
        if os.path.isfile(ffprobe_candidate) and os.access(ffprobe_candidate, os.X_OK):
            ffprobe_path = ffprobe_candidate
            
        # If both found, we're done
        if ffmpeg_path and ffprobe_path:
            break
    
    if not ffmpeg_path or not ffprobe_path:
        raise RuntimeError(
            "FFmpeg not found. Please install FFmpeg:\n"
            "  macOS: brew install ffmpeg\n"
            "  Windows: Download from https://ffmpeg.org/download.html\n\n"
            "Common installation locations checked:\n" +
            "\n".join(f"  - {p}" for p in common_paths)
        )
    
    return ffmpeg_path, ffprobe_path
```

### 2. Modificar o Construtor da Classe

Armazenar os caminhos completos como atributos da classe:

```python
def __init__(self, loudness_tolerance: float = 0.5):
    """
    Initialize the validator with configurable tolerance.
    
    Args:
        loudness_tolerance: Tolerance for loudness validation in LU (default: 0.5)
    """
    self.loudness_tolerance = loudness_tolerance
    
    # Find and store FFmpeg paths
    self.ffmpeg_path, self.ffprobe_path = self._find_ffmpeg_path()
    
    # Verify they work
    self._check_ffmpeg_availability()
```

### 3. Atualizar Método de Verificação

Usar os caminhos armazenados:

```python
def _check_ffmpeg_availability(self) -> None:
    """Check if FFmpeg and FFprobe are available and working."""
    try:
        subprocess.run([self.ffmpeg_path, '-version'], 
                     capture_output=True, 
                     check=True,
                     creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        raise RuntimeError(f"FFmpeg found at {self.ffmpeg_path} but failed to execute: {e}")
    
    try:
        subprocess.run([self.ffprobe_path, '-version'], 
                     capture_output=True, 
                     check=True,
                     creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        raise RuntimeError(f"FFprobe found at {self.ffprobe_path} but failed to execute: {e}")
```

### 4. Substituir Todas as Chamadas

Substituir todas as ocorrências de `'ffmpeg'` por `self.ffmpeg_path` e `'ffprobe'` por `self.ffprobe_path`:

**Localizações a modificar:**
- Linha 99: `_extract_audio_from_video()` - extração de áudio
- Linha 263: `_get_duration()` - obter duração
- Linha 276: `_get_channels()` - obter canais
- Linha 290: `_get_sample_rate()` - obter sample rate
- Linha 316: `_get_bit_depth()` - obter bit depth (primeira chamada)
- Linha 331: `_get_bit_depth()` - obter bit depth (segunda chamada)
- Linha 348: `_calculate_loudness()` - calcular loudness

## 📝 Mudanças Específicas

### Arquivo: `src/audio_validator.py`

#### Adicionar no início da classe (após linha 53):
```python
def _find_ffmpeg_path(self) -> tuple[str, str]:
    # [código completo da função acima]
```

#### Modificar `__init__` (linha 54-62):
```python
def __init__(self, loudness_tolerance: float = 0.5):
    self.loudness_tolerance = loudness_tolerance
    self.ffmpeg_path, self.ffprobe_path = self._find_ffmpeg_path()
    self._check_ffmpeg_availability()
```

#### Modificar `_check_ffmpeg_availability` (linha 64-80):
```python
def _check_ffmpeg_availability(self) -> None:
    # [código atualizado acima]
```

#### Modificar todas as chamadas subprocess:
- Linha 99: `self.ffmpeg_path` em vez de `'ffmpeg'`
- Linha 263: `self.ffprobe_path` em vez de `'ffprobe'`
- Linha 276: `self.ffprobe_path` em vez de `'ffprobe'`
- Linha 290: `self.ffprobe_path` em vez de `'ffprobe'`
- Linha 316: `self.ffprobe_path` em vez de `'ffprobe'`
- Linha 331: `self.ffprobe_path` em vez de `'ffprobe'`
- Linha 348: `self.ffmpeg_path` em vez de `'ffmpeg'`

## 🧪 Testes Necessários

### 1. Teste Local (Antes do Build)
```bash
cd media_validator
source venv/bin/activate
cd src
python gui.py
```

**Verificar:**
- ✅ Aplicação inicia sem erros
- ✅ Consegue validar arquivos WAV
- ✅ Consegue validar arquivos MP3
- ✅ Consegue validar arquivos MOV/MP4
- ✅ Mensagens de erro são claras se FFmpeg não estiver instalado

### 2. Teste do Executável
```bash
cd media_validator
source venv/bin/activate
pyinstaller media_validator.spec
```

**Verificar:**
- ✅ Build completa sem erros
- ✅ `dist/MediaValidator.app` é criado
- ✅ Aplicação abre sem erros
- ✅ Consegue validar arquivos

### 3. Teste do DMG
```bash
./create_dmg.sh
```

**Verificar:**
- ✅ DMG é criado com sucesso
- ✅ Aplicação instalada do DMG funciona
- ✅ Validação de arquivos funciona corretamente

## 🔄 Processo de Build Completo

```bash
# 1. Ativar ambiente virtual
cd media_validator
source venv/bin/activate

# 2. Limpar builds anteriores
rm -rf build dist

# 3. Construir executável
pyinstaller media_validator.spec

# 4. Testar executável
open dist/MediaValidator.app

# 5. Criar DMG (se tudo funcionar)
./create_dmg.sh
```

## 📚 Documentação a Atualizar

### README.md
Adicionar seção sobre como o FFmpeg é detectado:

```markdown
## 🔍 FFmpeg Detection

The Media Validator automatically detects FFmpeg in common macOS locations:
- `/opt/homebrew/bin/` (Apple Silicon)
- `/usr/local/bin/` (Intel Mac)
- System PATH

If FFmpeg is not found, you'll see a clear error message with installation instructions.
```

### TROUBLESHOOTING_MAC.md
Adicionar informações sobre detecção de FFmpeg:

```markdown
## FFmpeg Detection

The application automatically searches for FFmpeg in:
1. `/opt/homebrew/bin/` (Apple Silicon Macs)
2. `/usr/local/bin/` (Intel Macs)
3. System PATH directories

If you installed FFmpeg in a custom location, create a symlink:
```bash
sudo ln -s /path/to/your/ffmpeg /usr/local/bin/ffmpeg
sudo ln -s /path/to/your/ffprobe /usr/local/bin/ffprobe
```
```

## ✅ Checklist de Implementação

- [ ] Adicionar função `_find_ffmpeg_path()` na classe `MediaValidator`
- [ ] Modificar `__init__()` para usar a nova função
- [ ] Atualizar `_check_ffmpeg_availability()` para usar caminhos armazenados
- [ ] Substituir todas as 7 chamadas de `'ffmpeg'` e `'ffprobe'`
- [ ] Testar localmente com `python gui.py`
- [ ] Construir executável com PyInstaller
- [ ] Testar executável `.app`
- [ ] Criar DMG
- [ ] Testar aplicação instalada do DMG
- [ ] Atualizar documentação (README.md, TROUBLESHOOTING_MAC.md)
- [ ] Commit e push das mudanças

## 🎯 Resultado Esperado

Após implementar estas mudanças:

1. ✅ A aplicação `.app` encontrará automaticamente o FFmpeg
2. ✅ Funcionará em Macs Intel e Apple Silicon
3. ✅ Mensagens de erro serão mais claras e úteis
4. ✅ Não será necessário configurar PATH manualmente
5. ✅ O DMG funcionará imediatamente após instalação

## 📊 Impacto

**Arquivos modificados:**
- `src/audio_validator.py` (1 arquivo)

**Linhas modificadas:**
- ~60 linhas adicionadas (nova função)
- ~15 linhas modificadas (chamadas subprocess)

**Compatibilidade:**
- ✅ Mantém compatibilidade com código existente
- ✅ Não quebra funcionalidade atual
- ✅ Melhora experiência do usuário

---

**Criado por:** Bob (Plan Mode)
**Data:** 2026-06-15
**Versão:** 1.0