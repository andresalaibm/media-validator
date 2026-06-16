# 🚀 Guia de Deploy - IBM Cloud Code Engine

Este guia mostra como fazer deploy do Media Validator como aplicação web no IBM Cloud Code Engine.

## 📋 Pré-requisitos

1. **Conta IBM Cloud** ativa
2. **IBM Cloud CLI** instalado
3. **Docker** instalado (para testes locais)
4. **Código no GitHub** (já feito ✅)

## 🔧 Instalação do IBM Cloud CLI

### macOS
```bash
curl -fsSL https://clis.cloud.ibm.com/install/osx | sh
```

### Linux
```bash
curl -fsSL https://clis.cloud.ibm.com/install/linux | sh
```

### Windows
Download: https://github.com/IBM-Cloud/ibm-cloud-cli-release/releases

### Verificar instalação
```bash
ibmcloud --version
```

## 🔑 Login no IBM Cloud

```bash
# Login
ibmcloud login --sso

# Selecione sua conta IBM quando solicitado

# Instalar plugin Code Engine
ibmcloud plugin install code-engine

# Verificar
ibmcloud plugin list
```

## 🧪 Teste Local (Opcional mas Recomendado)

Antes de fazer deploy, teste localmente:

### 1. Instalar dependências
```bash
cd /Users/andresala/Desktop/media_validator
pip install streamlit pandas
```

### 2. Executar localmente
```bash
streamlit run app.py
```

Acesse: http://localhost:8501

### 3. Testar com Docker
```bash
# Build da imagem
docker build -t media-validator .

# Executar container
docker run -p 8080:8080 media-validator

# Acessar
open http://localhost:8080
```

## 🚀 Deploy no IBM Cloud Code Engine

### Método 1: Deploy Direto do GitHub (Recomendado)

#### Passo 1: Criar projeto Code Engine
```bash
# Selecionar região (escolha a mais próxima)
ibmcloud target -r us-south  # ou us-east, eu-de, etc.

# Criar projeto
ibmcloud ce project create --name media-validator-project

# Selecionar projeto
ibmcloud ce project select --name media-validator-project
```

#### Passo 2: Criar aplicação do GitHub
```bash
ibmcloud ce application create \
  --name media-validator \
  --build-source https://github.ibm.com/Andre-Sala/media-validator \
  --build-context-dir . \
  --build-dockerfile Dockerfile \
  --port 8080 \
  --min-scale 1 \
  --max-scale 3 \
  --cpu 1 \
  --memory 2G \
  --registry-secret ibm-container-registry
```

**Nota:** Se o repositório for privado, você precisará criar um secret:
```bash
ibmcloud ce registry create \
  --name github-access \
  --server github.ibm.com \
  --username SEU-USERNAME \
  --password SEU-PERSONAL-ACCESS-TOKEN
```

Então use `--registry-secret github-access` no comando de criação.

#### Passo 3: Verificar status
```bash
# Ver status da aplicação
ibmcloud ce application get --name media-validator

# Ver logs
ibmcloud ce application logs --name media-validator
```

#### Passo 4: Obter URL
```bash
ibmcloud ce application get --name media-validator --output url
```

A URL será algo como:
```
https://media-validator.xxxxxx.us-south.codeengine.appdomain.cloud
```

### Método 2: Deploy via Container Registry

Se preferir usar IBM Container Registry:

#### Passo 1: Build e push da imagem
```bash
# Login no Container Registry
ibmcloud cr login

# Criar namespace (se não existir)
ibmcloud cr namespace-add media-validator-ns

# Build e tag da imagem
docker build -t us.icr.io/media-validator-ns/media-validator:latest .

# Push para registry
docker push us.icr.io/media-validator-ns/media-validator:latest
```

#### Passo 2: Deploy da imagem
```bash
ibmcloud ce application create \
  --name media-validator \
  --image us.icr.io/media-validator-ns/media-validator:latest \
  --port 8080 \
  --min-scale 1 \
  --max-scale 3 \
  --cpu 1 \
  --memory 2G
```

## 🔄 Atualizar Aplicação

Quando fizer mudanças no código:

### Se usou deploy do GitHub:
```bash
# Code Engine detecta mudanças automaticamente no GitHub
# Ou force um rebuild:
ibmcloud ce application update --name media-validator --rebuild
```

### Se usou Container Registry:
```bash
# Rebuild e push
docker build -t us.icr.io/media-validator-ns/media-validator:latest .
docker push us.icr.io/media-validator-ns/media-validator:latest

# Atualizar aplicação
ibmcloud ce application update --name media-validator
```

## 🔒 Configurar Acesso Restrito (Opcional)

Para restringir acesso apenas a usuários IBM:

```bash
# Criar IAM policy
ibmcloud ce application update \
  --name media-validator \
  --visibility project
```

Ou configure autenticação via IBM App ID.

## 📊 Monitoramento

### Ver logs em tempo real
```bash
ibmcloud ce application logs --name media-validator --follow
```

### Ver métricas
```bash
ibmcloud ce application get --name media-validator
```

### Acessar dashboard
```bash
ibmcloud ce project current
# Copie o URL e abra no navegador
```

## 💰 Custos

IBM Cloud Code Engine tem:
- **Free tier**: Primeiros recursos são gratuitos
- **Pay-as-you-go**: Paga apenas pelo que usar
- **Escala para zero**: Quando não está em uso, não cobra

**Estimativa para uso interno:**
- Uso leve (< 100 validações/dia): **Grátis**
- Uso moderado: **< $10/mês**

## 🔧 Configurações Avançadas

### Aumentar recursos
```bash
ibmcloud ce application update \
  --name media-validator \
  --cpu 2 \
  --memory 4G \
  --max-scale 5
```

### Adicionar variáveis de ambiente
```bash
ibmcloud ce application update \
  --name media-validator \
  --env KEY=VALUE
```

### Configurar domínio customizado
```bash
ibmcloud ce application update \
  --name media-validator \
  --domain media-validator.ibm.com
```

## 🆘 Solução de Problemas

### Aplicação não inicia
```bash
# Ver logs detalhados
ibmcloud ce application logs --name media-validator --tail 100

# Ver eventos
ibmcloud ce application events --name media-validator
```

### Build falha
```bash
# Ver logs do build
ibmcloud ce buildrun logs --name media-validator-xxxxx
```

### Erro de memória
```bash
# Aumentar memória
ibmcloud ce application update --name media-validator --memory 4G
```

### FFmpeg não encontrado
- Verifique se o Dockerfile instala FFmpeg corretamente
- Teste localmente com Docker primeiro

## 📝 Comandos Úteis

```bash
# Listar aplicações
ibmcloud ce application list

# Ver detalhes
ibmcloud ce application get --name media-validator

# Deletar aplicação
ibmcloud ce application delete --name media-validator

# Listar projetos
ibmcloud ce project list

# Selecionar projeto
ibmcloud ce project select --name media-validator-project
```

## 🎉 Compartilhar com o Time

Após o deploy, compartilhe a URL com seu time:

```
https://media-validator.xxxxxx.us-south.codeengine.appdomain.cloud
```

**Instruções para o time:**
1. Acesse a URL
2. Faça upload dos arquivos de mídia
3. Clique em "Validate Files"
4. Veja os resultados e exporte se necessário

## 📚 Recursos Adicionais

- **IBM Cloud Code Engine Docs**: https://cloud.ibm.com/docs/codeengine
- **Streamlit Docs**: https://docs.streamlit.io
- **Suporte IBM Cloud**: https://cloud.ibm.com/unifiedsupport

---

## 🚀 Quick Start (TL;DR)

```bash
# 1. Login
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

**Pronto! Sua aplicação está online! 🎉**