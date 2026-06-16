#!/bin/bash
# Script para criar DMG instalador do Media Validator

echo "📦 Criando DMG instalador do Media Validator..."
echo ""

# Verificar se o app existe
if [ ! -d "dist/MediaValidator.app" ]; then
    echo "❌ MediaValidator.app não encontrado em dist/"
    echo "   Execute primeiro: pyinstaller MediaValidator.spec"
    exit 1
fi

# Configurações
APP_NAME="MediaValidator"
DMG_NAME="MediaValidator-Installer"
VERSION="2.0.0"
DMG_DIR="dmg_temp"
DMG_FILE="dist/${DMG_NAME}.dmg"

# Limpar DMG anterior
rm -f "$DMG_FILE"
rm -rf "$DMG_DIR"

# Criar diretório temporário
echo "📁 Criando estrutura do DMG..."
mkdir -p "$DMG_DIR"

# Copiar app
echo "📋 Copiando aplicativo..."
cp -R "dist/MediaValidator.app" "$DMG_DIR/"

# Criar link simbólico para Applications
echo "🔗 Criando link para Applications..."
ln -s /Applications "$DMG_DIR/Applications"

# Criar arquivo README com instruções
echo "📝 Criando instruções de instalação..."
cat > "$DMG_DIR/LEIA-ME.txt" << 'EOF'
═══════════════════════════════════════════════════════════
    MEDIA VALIDATOR - INSTALAÇÃO
═══════════════════════════════════════════════════════════

📦 INSTALAÇÃO DO APLICATIVO:

1. Arraste o ícone "MediaValidator" para a pasta "Applications"
2. Aguarde a cópia ser concluída
3. Pronto! O aplicativo está instalado

🚀 COMO USAR:

1. Abra o "MediaValidator" da pasta Applications
2. Arraste seus arquivos de áudio/vídeo para a janela
3. Aguarde a validação
4. Veja os resultados!

⚠️  REQUISITO IMPORTANTE - FFmpeg:

O Media Validator precisa do FFmpeg para funcionar.

OPÇÃO 1 - Instalação Automática (Recomendado):
1. Abra o Terminal (Aplicativos > Utilitários > Terminal)
2. Cole este comando e pressione Enter:
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
3. Depois instale o FFmpeg:
   brew install ffmpeg

OPÇÃO 2 - Download Manual:
1. Visite: https://ffmpeg.org/download.html
2. Baixe a versão para macOS
3. Siga as instruções de instalação

📋 FORMATOS SUPORTADOS:

✓ WAV - Arquivos de áudio
✓ MP3 - Arquivos de áudio
✓ MOV - Vídeos (extrai áudio automaticamente)
✓ MP4 - Vídeos (extrai áudio automaticamente)

🎯 VALIDAÇÃO:

O aplicativo verifica:
- Canais: Estéreo (2)
- Sample Rate: 48000 Hz
- Bit Depth: 24-bit
- Loudness: -17.0 LUFS (±0.5)
- True Peak: ≤ -1.0 dBTP

💡 DICAS:

- Arraste múltiplos arquivos de uma vez
- Exporte resultados em CSV ou JSON
- Veja progresso detalhado de cada etapa

📧 SUPORTE:

Para dúvidas ou problemas, consulte o README.md incluído
ou visite a documentação do projeto.

═══════════════════════════════════════════════════════════
Media Validator v2.0.0
═══════════════════════════════════════════════════════════
EOF

# Criar arquivo de instruções HTML (mais bonito)
cat > "$DMG_DIR/Instruções.html" << 'EOF'
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Media Validator - Instalação</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            max-width: 800px;
            margin: 40px auto;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #333;
        }
        .container {
            background: white;
            border-radius: 12px;
            padding: 40px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
        }
        h1 {
            color: #667eea;
            border-bottom: 3px solid #667eea;
            padding-bottom: 10px;
        }
        h2 {
            color: #764ba2;
            margin-top: 30px;
        }
        .step {
            background: #f8f9fa;
            border-left: 4px solid #667eea;
            padding: 15px;
            margin: 15px 0;
            border-radius: 4px;
        }
        .warning {
            background: #fff3cd;
            border-left: 4px solid #ffc107;
            padding: 15px;
            margin: 15px 0;
            border-radius: 4px;
        }
        .success {
            background: #d4edda;
            border-left: 4px solid #28a745;
            padding: 15px;
            margin: 15px 0;
            border-radius: 4px;
        }
        code {
            background: #f4f4f4;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Monaco', 'Courier New', monospace;
            font-size: 14px;
        }
        .emoji {
            font-size: 24px;
            margin-right: 10px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1><span class="emoji">🎬</span>Media Validator - Guia de Instalação</h1>
        
        <h2><span class="emoji">📦</span>Passo 1: Instalar o Aplicativo</h2>
        <div class="step">
            <strong>1.</strong> Arraste o ícone <strong>MediaValidator</strong> para a pasta <strong>Applications</strong><br>
            <strong>2.</strong> Aguarde a cópia ser concluída<br>
            <strong>3.</strong> Pronto! O aplicativo está instalado
        </div>
        
        <h2><span class="emoji">⚠️</span>Passo 2: Instalar FFmpeg (Obrigatório)</h2>
        <div class="warning">
            <strong>IMPORTANTE:</strong> O Media Validator precisa do FFmpeg para funcionar!
        </div>
        
        <h3>Opção 1: Instalação Automática (Recomendado)</h3>
        <div class="step">
            <strong>1.</strong> Abra o <strong>Terminal</strong> (Aplicativos → Utilitários → Terminal)<br>
            <strong>2.</strong> Cole este comando e pressione Enter:<br>
            <code>/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"</code><br>
            <strong>3.</strong> Depois instale o FFmpeg:<br>
            <code>brew install ffmpeg</code>
        </div>
        
        <h3>Opção 2: Download Manual</h3>
        <div class="step">
            <strong>1.</strong> Visite: <a href="https://ffmpeg.org/download.html">https://ffmpeg.org/download.html</a><br>
            <strong>2.</strong> Baixe a versão para macOS<br>
            <strong>3.</strong> Siga as instruções de instalação
        </div>
        
        <h2><span class="emoji">🚀</span>Como Usar</h2>
        <div class="success">
            <strong>1.</strong> Abra o <strong>MediaValidator</strong> da pasta Applications<br>
            <strong>2.</strong> Arraste seus arquivos de áudio/vídeo para a janela<br>
            <strong>3.</strong> Aguarde a validação<br>
            <strong>4.</strong> Veja os resultados detalhados!
        </div>
        
        <h2><span class="emoji">📋</span>Formatos Suportados</h2>
        <ul>
            <li>✅ <strong>WAV</strong> - Arquivos de áudio</li>
            <li>✅ <strong>MP3</strong> - Arquivos de áudio</li>
            <li>✅ <strong>MOV</strong> - Vídeos (extrai áudio automaticamente)</li>
            <li>✅ <strong>MP4</strong> - Vídeos (extrai áudio automaticamente)</li>
        </ul>
        
        <h2><span class="emoji">🎯</span>O que é Validado</h2>
        <ul>
            <li>Canais: Estéreo (2)</li>
            <li>Sample Rate: 48000 Hz</li>
            <li>Bit Depth: 24-bit</li>
            <li>Loudness: -17.0 LUFS (±0.5)</li>
            <li>True Peak: ≤ -1.0 dBTP</li>
        </ul>
        
        <h2><span class="emoji">💡</span>Dicas</h2>
        <ul>
            <li>Arraste múltiplos arquivos de uma vez para validação em lote</li>
            <li>Exporte resultados em CSV ou JSON</li>
            <li>Acompanhe o progresso detalhado de cada etapa</li>
        </ul>
        
        <hr style="margin: 30px 0; border: none; border-top: 1px solid #ddd;">
        <p style="text-align: center; color: #666;">
            <strong>Media Validator v2.0.0</strong><br>
            Validação profissional de áudio e vídeo
        </p>
    </div>
</body>
</html>
EOF

# Criar arquivo .DS_Store para posicionamento dos ícones (opcional)
echo "🎨 Configurando layout do DMG..."

# Criar DMG temporário
echo "💿 Criando arquivo DMG..."
hdiutil create -volname "Media Validator" \
    -srcfolder "$DMG_DIR" \
    -ov -format UDZO \
    "$DMG_FILE"

if [ $? -eq 0 ]; then
    # Limpar
    rm -rf "$DMG_DIR"
    
    echo ""
    echo "═══════════════════════════════════════════════════════════"
    echo "✅ DMG criado com sucesso!"
    echo "═══════════════════════════════════════════════════════════"
    echo ""
    echo "📦 Arquivo: $DMG_FILE"
    echo "📏 Tamanho: $(du -h "$DMG_FILE" | cut -f1)"
    echo ""
    echo "🎉 O instalador está pronto para distribuição!"
    echo ""
    echo "Para testar:"
    echo "  open $DMG_FILE"
    echo ""
    echo "Para distribuir:"
    echo "  Compartilhe o arquivo $DMG_FILE"
    echo ""
else
    echo ""
    echo "❌ Erro ao criar DMG"
    rm -rf "$DMG_DIR"
    exit 1
fi

# Made with Bob
