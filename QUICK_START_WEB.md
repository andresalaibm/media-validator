# 🚀 Quick Start - Versão Web

Guia rápido para testar e usar a versão web do Media Validator.

## 🧪 Teste Local (Agora mesmo!)

### 1. Instalar dependências
```bash
cd /Users/andresala/Desktop/media_validator
pip install streamlit pandas
```

### 2. Executar aplicação
```bash
streamlit run app.py
```

### 3. Acessar no navegador
A aplicação abrirá automaticamente em:
```
http://localhost:8501
```

**Pronto!** Você já pode testar a interface web localmente! 🎉

---

## 🌐 Deploy Online (IBM Cloud)

Para disponibilizar online para seu time, siga o guia completo:
📖 [IBM_CLOUD_DEPLOY_GUIDE.md](IBM_CLOUD_DEPLOY_GUIDE.md)

### Resumo do Deploy:
```bash
# 1. Login IBM Cloud
ibmcloud login --sso

# 2. Instalar plugin
ibmcloud plugin install code-engine

# 3. Criar projeto
ibmcloud ce project create --name media-validator-project
ibmcloud ce project select --name media-validator-project

# 4. Deploy
ibmcloud ce application create \
  --name media-validator \
  --build-source https://github.ibm.com/Andre-Sala/media-validator \
  --build-context-dir . \
  --port 8080 \
  --min-scale 1 \
  --max-scale 3

# 5. Obter URL
ibmcloud ce application get --name media-validator --output url
```

**Tempo estimado:** 10-15 minutos

---

## 📱 Como Usar a Interface Web

### 1. Upload de Arquivos
- Clique em "Browse files" ou arraste arquivos
- Suporta: WAV, MP3, MOV, MP4
- Múltiplos arquivos de uma vez

### 2. Validação
- Clique em "🔍 Validate Files"
- Aguarde a barra de progresso
- Veja resultados em tempo real

### 3. Resultados
- ✅ **PASS** = Verde (aprovado)
- ❌ **FAIL** = Vermelho (reprovado)
- ⚠️ **WARNING** = Laranja (atenção)

### 4. Exportar
- **CSV**: Para Excel/planilhas
- **JSON**: Para processamento automatizado

---

## 🆚 Comparação: Desktop vs Web

| Recurso | Desktop (Tkinter) | Web (Streamlit) |
|---------|-------------------|-----------------|
| Interface | ✅ Nativa | ✅ Navegador |
| Instalação | ⚠️ Precisa instalar | ✅ Apenas URL |
| Compartilhar | ❌ Difícil | ✅ Fácil (link) |
| Atualizações | ⚠️ Manual | ✅ Automático |
| Acesso | 💻 Local | 🌐 Qualquer lugar |
| FFmpeg | ⚠️ Instalar local | ✅ Já incluído |

**Recomendação:** Use a versão web para compartilhar com o time!

---

## 🔧 Solução de Problemas

### Erro: "streamlit: command not found"
```bash
pip install streamlit pandas
```

### Erro: "FFmpeg not found" (local)
```bash
# macOS
brew install ffmpeg

# Verificar
ffmpeg -version
```

### Porta 8501 já em uso
```bash
streamlit run app.py --server.port 8502
```

### Aplicação não abre automaticamente
Abra manualmente: http://localhost:8501

---

## 💡 Dicas

### Teste com arquivo de exemplo
Use os arquivos em `input/` para testar:
```bash
ls input/
```

### Ver logs em tempo real
```bash
streamlit run app.py --logger.level=debug
```

### Parar aplicação
Pressione `Ctrl+C` no terminal

---

## 📞 Próximos Passos

1. ✅ **Teste local** (você está aqui!)
2. 🚀 **Deploy no IBM Cloud** → [IBM_CLOUD_DEPLOY_GUIDE.md](IBM_CLOUD_DEPLOY_GUIDE.md)
3. 👥 **Compartilhe com o time** → Envie a URL
4. 📊 **Monitore uso** → Dashboard IBM Cloud

---

## 🎯 Diferenças da Versão Desktop

A versão web mantém **todas as funcionalidades** da versão desktop:
- ✅ Validação completa (canais, sample rate, bit depth, loudness, true peak)
- ✅ Suporte a WAV, MP3, MOV, MP4
- ✅ Processamento em lote
- ✅ Exportação CSV/JSON
- ✅ Conformidade ITU-R BS.1770 / EBU R128

**Plus:**
- ✨ Interface mais moderna
- ✨ Acesso via navegador
- ✨ Fácil de compartilhar
- ✨ Sem instalação para usuários

---

**Pronto para testar?** Execute: `streamlit run app.py` 🚀