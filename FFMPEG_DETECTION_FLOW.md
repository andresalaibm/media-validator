# 🔍 Fluxo de Detecção do FFmpeg

## Diagrama de Fluxo

```mermaid
flowchart TD
    Start[Iniciar MediaValidator] --> Init[__init__ chamado]
    Init --> FindFFmpeg[_find_ffmpeg_path]
    
    FindFFmpeg --> CheckPaths{Verificar localizações<br/>comuns}
    
    CheckPaths --> Path1[/opt/homebrew/bin<br/>Apple Silicon]
    CheckPaths --> Path2[/usr/local/bin<br/>Intel Mac]
    CheckPaths --> Path3[/usr/bin<br/>Sistema]
    CheckPaths --> Path4[PATH env variable]
    
    Path1 --> CheckExec1{ffmpeg e ffprobe<br/>existem e são<br/>executáveis?}
    Path2 --> CheckExec2{ffmpeg e ffprobe<br/>existem e são<br/>executáveis?}
    Path3 --> CheckExec3{ffmpeg e ffprobe<br/>existem e são<br/>executáveis?}
    Path4 --> CheckExec4{ffmpeg e ffprobe<br/>existem e são<br/>executáveis?}
    
    CheckExec1 -->|Sim| Found[Caminhos encontrados]
    CheckExec2 -->|Sim| Found
    CheckExec3 -->|Sim| Found
    CheckExec4 -->|Sim| Found
    
    CheckExec1 -->|Não| CheckExec2
    CheckExec2 -->|Não| CheckExec3
    CheckExec3 -->|Não| CheckExec4
    CheckExec4 -->|Não| NotFound[FFmpeg não encontrado]
    
    Found --> Store[Armazenar em<br/>self.ffmpeg_path<br/>self.ffprobe_path]
    Store --> Verify[_check_ffmpeg_availability]
    
    Verify --> TestFFmpeg{Testar ffmpeg<br/>-version}
    TestFFmpeg -->|Sucesso| TestFFprobe{Testar ffprobe<br/>-version}
    TestFFmpeg -->|Falha| Error1[RuntimeError:<br/>FFmpeg não executa]
    
    TestFFprobe -->|Sucesso| Ready[✅ Pronto para usar]
    TestFFprobe -->|Falha| Error2[RuntimeError:<br/>FFprobe não executa]
    
    NotFound --> Error3[RuntimeError:<br/>FFmpeg não instalado]
    
    Error1 --> ShowError[Mostrar erro ao usuário]
    Error2 --> ShowError
    Error3 --> ShowError
    
    Ready --> UseFFmpeg[Usar self.ffmpeg_path<br/>em todas as chamadas]
    
    UseFFmpeg --> Extract[_extract_audio_from_video]
    UseFFmpeg --> Duration[_get_duration]
    UseFFmpeg --> Channels[_get_channels]
    UseFFmpeg --> SampleRate[_get_sample_rate]
    UseFFmpeg --> BitDepth[_get_bit_depth]
    UseFFmpeg --> Loudness[_calculate_loudness]
    
    Extract --> Success[✅ Validação completa]
    Duration --> Success
    Channels --> Success
    SampleRate --> Success
    BitDepth --> Success
    Loudness --> Success
    
    style Start fill:#e1f5ff
    style Ready fill:#c8e6c9
    style Success fill:#c8e6c9
    style Error1 fill:#ffcdd2
    style Error2 fill:#ffcdd2
    style Error3 fill:#ffcdd2
    style ShowError fill:#ffcdd2
    style Found fill:#fff9c4
    style Store fill:#fff9c4
```

## Comparação: Antes vs Depois

### ❌ Antes (Problema)

```mermaid
flowchart LR
    App[App .app] --> Call[subprocess.run ffmpeg]
    Call --> Search{Buscar no PATH<br/>do bundle}
    Search -->|PATH vazio| NotFound[❌ Não encontrado]
    NotFound --> Error[Erro: FFmpeg not found]
    
    style App fill:#e1f5ff
    style NotFound fill:#ffcdd2
    style Error fill:#ffcdd2
```

**Problema:** O bundle `.app` não tem acesso ao PATH do usuário onde o Homebrew instala o FFmpeg.

### ✅ Depois (Solução)

```mermaid
flowchart LR
    App[App .app] --> Detect[Detectar FFmpeg<br/>em paths conhecidos]
    Detect --> Check1[/opt/homebrew/bin]
    Detect --> Check2[/usr/local/bin]
    Detect --> Check3[PATH env]
    
    Check1 --> Found{Encontrado?}
    Check2 --> Found
    Check3 --> Found
    
    Found -->|Sim| Store[Armazenar caminho<br/>completo]
    Store --> Use[Usar caminho<br/>em todas chamadas]
    Use --> Success[✅ Funciona]
    
    Found -->|Não| Error[❌ Erro claro]
    
    style App fill:#e1f5ff
    style Success fill:#c8e6c9
    style Store fill:#fff9c4
    style Use fill:#fff9c4
    style Error fill:#ffcdd2
```

**Solução:** Busca ativa em localizações conhecidas e armazena o caminho completo.

## Localizações de Busca (Ordem)

```mermaid
graph TD
    Search[Buscar FFmpeg] --> L1[1. /opt/homebrew/bin]
    L1 --> L2[2. /usr/local/bin]
    L2 --> L3[3. /usr/bin]
    L3 --> L4[4. Diretórios no PATH]
    
    L1 -.->|Apple Silicon| M1[Macs M1/M2/M3]
    L2 -.->|Intel| Intel[Macs Intel]
    L3 -.->|Sistema| System[Instalação sistema]
    L4 -.->|Custom| Custom[Instalação customizada]
    
    style Search fill:#e1f5ff
    style L1 fill:#fff9c4
    style L2 fill:#fff9c4
    style L3 fill:#fff9c4
    style L4 fill:#fff9c4
```

## Exemplo de Uso

```mermaid
sequenceDiagram
    participant User
    participant GUI
    participant Validator
    participant FFmpeg
    
    User->>GUI: Arrasta arquivo MOV
    GUI->>Validator: validate_file(video.mov)
    
    Note over Validator: Usa self.ffmpeg_path<br/>já detectado na inicialização
    
    Validator->>FFmpeg: /opt/homebrew/bin/ffmpeg<br/>-i video.mov ...
    FFmpeg-->>Validator: Áudio extraído
    
    Validator->>FFmpeg: /opt/homebrew/bin/ffprobe<br/>-v error ...
    FFmpeg-->>Validator: Metadados
    
    Validator->>FFmpeg: /opt/homebrew/bin/ffmpeg<br/>-af loudnorm ...
    FFmpeg-->>Validator: Loudness data
    
    Validator-->>GUI: ValidationResult
    GUI-->>User: ✅ PASS/FAIL
    
    Note over User,FFmpeg: Todos os comandos usam<br/>caminho completo detectado
```

## Benefícios da Solução

```mermaid
mindmap
  root((Solução<br/>FFmpeg PATH))
    Compatibilidade
      Apple Silicon
      Intel Mac
      Instalações custom
    Robustez
      Busca múltiplas localizações
      Fallback para PATH
      Mensagens de erro claras
    Experiência
      Funciona out-of-the-box
      Sem configuração manual
      Erro informativo se falhar
    Manutenção
      Código centralizado
      Fácil de testar
      Fácil de estender
```

---

**Criado por:** Bob (Plan Mode)
**Data:** 2026-06-15