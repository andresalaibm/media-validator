#!/bin/bash
# Script de build corrigido para MediaValidator no Mac
# Aplica patch no tkinterdnd2 e builda o app

echo "🎬 MediaValidator - Build com Patch para tkinterdnd2"
echo "======================================================"
echo ""

# Verificar se está no diretório correto
if [ ! -f "patch_tkinterdnd2.py" ]; then
    echo "❌ Execute este script da raiz do projeto media_validator"
    exit 1
fi

# Ativar venv se existir
if [ -d "venv" ]; then
    echo "🔌 Ativando ambiente virtual..."
    source venv/bin/activate
else
    echo "⚠️  Ambiente virtual não encontrado. Criando..."
    python3 -m venv venv
    source venv/bin/activate
    echo "📦 Instalando dependências..."
    pip install -r requirements.txt
fi

echo ""
echo "🔧 Passo 1: Aplicando patch no tkinterdnd2..."
python3 patch_tkinterdnd2.py

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Patch falhou. Verifique o erro acima."
    echo "   Tente reinstalar tkinterdnd2:"
    echo "   pip install --force-reinstall tkinterdnd2"
    exit 1
fi

echo ""
echo "🧹 Passo 2: Limpando builds anteriores..."
rm -rf build dist

echo ""
echo "📦 Passo 3: Buildando com PyInstaller..."
echo ""

# Ir para o diretório src onde está o gui.py
cd src

pyinstaller \
    --name "MediaValidator" \
    --windowed \
    --onefile \
    --noconfirm \
    --collect-all tkinterdnd2 \
    --hidden-import tkinterdnd2 \
    --hidden-import tkinterdnd2.TkinterDnD \
    --hidden-import audio_validator \
    --additional-hooks-dir=../hooks \
    gui.py

BUILD_STATUS=$?

# Voltar para raiz
cd ..

if [ $BUILD_STATUS -eq 0 ]; then
    # Mover o app para dist na raiz
    if [ -d "src/dist/MediaValidator.app" ]; then
        mkdir -p dist
        mv src/dist/MediaValidator.app dist/
        rm -rf src/dist src/build
    fi
    
    echo ""
    echo "============================================================"
    echo "✅ Build concluído com sucesso!"
    echo "============================================================"
    echo ""
    echo "📱 Aplicativo criado em: dist/MediaValidator.app"
    echo ""
    echo "🧪 Para testar:"
    echo "   open dist/MediaValidator.app"
    echo ""
    echo "📦 Para distribuir:"
    echo "   cd dist && zip -r MediaValidator.zip MediaValidator.app"
    echo ""
    echo "⚠️  Nota: Usuários precisarão ter FFmpeg instalado"
    echo "   Instalação: brew install ffmpeg"
    echo ""
else
    echo ""
    echo "============================================================"
    echo "❌ Build falhou. Verifique os erros acima."
    echo "============================================================"
    echo ""
    echo "💡 Dicas:"
    echo "   1. Certifique-se de que o venv está ativado"
    echo "   2. Reinstale dependências: pip install -r requirements.txt"
    echo "   3. Verifique se o patch foi aplicado corretamente"
    echo ""
    exit 1
fi

# Desativar venv
deactivate

# Made with Bob
