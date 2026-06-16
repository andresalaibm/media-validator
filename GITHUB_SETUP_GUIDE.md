# 📘 Guia de Setup no IBM GitHub Enterprise

Este guia irá ajudá-lo a publicar o Media Validator no IBM GitHub Enterprise.

## 🔐 Pré-requisitos

1. **Acesso ao IBM GitHub Enterprise**
   - URL: `https://github.ibm.com`
   - Você precisa ter uma conta IBM w3id ativa
   - Acesso via VPN IBM (se necessário)

2. **Git configurado localmente**
   ```bash
   git config --global user.name "Seu Nome"
   git config --global user.email "seu.email@ibm.com"
   ```

3. **SSH Key configurada (Recomendado)**
   - Mais seguro que HTTPS
   - Não precisa digitar senha toda vez

## 🔑 Configurar SSH Key (Recomendado)

### 1. Verificar se já tem SSH key

```bash
ls -la ~/.ssh
```

Procure por arquivos como `id_rsa.pub`, `id_ed25519.pub`, etc.

### 2. Criar nova SSH key (se necessário)

```bash
ssh-keygen -t ed25519 -C "seu.email@ibm.com"
```

Pressione Enter para aceitar o local padrão e defina uma senha (opcional).

### 3. Adicionar SSH key ao ssh-agent

```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
```

### 4. Copiar a chave pública

```bash
cat ~/.ssh/id_ed25519.pub
```

Copie todo o conteúdo que aparecer.

### 5. Adicionar no IBM GitHub Enterprise

1. Acesse: https://github.ibm.com/settings/keys
2. Clique em "New SSH key"
3. Dê um título (ex: "MacBook Pro")
4. Cole a chave pública
5. Clique em "Add SSH key"

### 6. Testar conexão

```bash
ssh -T git@github.ibm.com
```

Você deve ver: `Hi username! You've successfully authenticated...`

## 📦 Criar Repositório no IBM GitHub Enterprise

### Opção 1: Via Interface Web

1. Acesse: https://github.ibm.com
2. Clique no botão "+" no canto superior direito
3. Selecione "New repository"
4. Preencha:
   - **Repository name**: `media-validator`
   - **Description**: `Audio/Video validation tool for IBM internal use`
   - **Visibility**: 
     - ✅ **Internal** (recomendado para ferramentas de time)
     - ou **Private** (se for apenas para seu time específico)
   - ⚠️ **NÃO** marque "Initialize this repository with a README"
5. Clique em "Create repository"

### Opção 2: Via GitHub CLI (se disponível)

```bash
gh repo create media-validator --internal --source=. --remote=origin
```

## 🚀 Fazer Push do Código

### 1. Adicionar remote do IBM GitHub

**Com SSH (Recomendado):**
```bash
cd /Users/andresala/Desktop/media_validator
git remote add origin git@github.ibm.com:SEU-USERNAME/media-validator.git
```

**Com HTTPS (alternativa):**
```bash
cd /Users/andresala/Desktop/media_validator
git remote add origin https://github.ibm.com/SEU-USERNAME/media-validator.git
```

> ⚠️ **IMPORTANTE**: Substitua `SEU-USERNAME` pelo seu username IBM GitHub

### 2. Verificar remote

```bash
git remote -v
```

Deve mostrar:
```
origin  git@github.ibm.com:SEU-USERNAME/media-validator.git (fetch)
origin  git@github.ibm.com:SEU-USERNAME/media-validator.git (push)
```

### 3. Fazer push do código

```bash
git push -u origin main
```

Se você estiver usando `master` em vez de `main`:
```bash
git branch -M main  # Renomeia para main
git push -u origin main
```

## ✅ Verificar Upload

1. Acesse: `https://github.ibm.com/SEU-USERNAME/media-validator`
2. Você deve ver todos os arquivos do projeto
3. O README_GITHUB.md será exibido na página principal

## 👥 Compartilhar com seu Time

### Adicionar Colaboradores

1. No repositório, vá em **Settings** → **Collaborators and teams**
2. Clique em "Add people" ou "Add teams"
3. Busque por membros do time ou nome do time
4. Selecione o nível de acesso:
   - **Read**: Apenas visualizar e clonar
   - **Write**: Pode fazer push e criar branches
   - **Admin**: Controle total

### Compartilhar Link

Envie o link do repositório para seu time:
```
https://github.ibm.com/SEU-USERNAME/media-validator
```

## 📋 Comandos Úteis

### Clonar o repositório (para outros membros do time)

```bash
git clone git@github.ibm.com:SEU-USERNAME/media-validator.git
```

### Atualizar código local

```bash
git pull origin main
```

### Fazer mudanças e push

```bash
# Fazer mudanças nos arquivos
git add .
git commit -m "Descrição das mudanças"
git push origin main
```

### Criar branch para nova feature

```bash
git checkout -b feature/nova-funcionalidade
# Fazer mudanças
git add .
git commit -m "Adiciona nova funcionalidade"
git push origin feature/nova-funcionalidade
```

## 🔒 Boas Práticas de Segurança

### ✅ O que PODE ir no repositório:
- ✅ Código fonte
- ✅ Documentação
- ✅ Scripts de build
- ✅ Arquivos de configuração (sem credenciais)
- ✅ Exemplos e testes

### ❌ O que NÃO DEVE ir no repositório:
- ❌ Credenciais (passwords, API keys, tokens)
- ❌ Dados de clientes
- ❌ Informações confidenciais da IBM
- ❌ Arquivos de mídia grandes (use .gitignore)
- ❌ Builds compilados (executáveis)

### Verificar antes de commit:

```bash
# Ver o que será commitado
git status
git diff

# Verificar se não há credenciais
grep -r "password\|api_key\|secret\|token" .
```

## 🆘 Solução de Problemas

### Erro: "Permission denied (publickey)"

**Solução**: Sua SSH key não está configurada corretamente.
```bash
ssh-add ~/.ssh/id_ed25519
ssh -T git@github.ibm.com
```

### Erro: "remote: Repository not found"

**Solução**: Verifique se o nome do repositório e username estão corretos.
```bash
git remote -v
git remote set-url origin git@github.ibm.com:USERNAME-CORRETO/media-validator.git
```

### Erro: "failed to push some refs"

**Solução**: Alguém fez push antes de você. Faça pull primeiro.
```bash
git pull origin main --rebase
git push origin main
```

### Erro: "Authentication failed" (HTTPS)

**Solução**: Use Personal Access Token em vez de senha.
1. Acesse: https://github.ibm.com/settings/tokens
2. Gere um novo token
3. Use o token como senha ao fazer push

## 📞 Suporte

- **IBM GitHub Enterprise**: https://github.ibm.com/support
- **Documentação Git**: https://git-scm.com/doc
- **IBM GitHub Docs**: https://github.ibm.com/docs

## 🎉 Próximos Passos

Após o push bem-sucedido:

1. ✅ Adicione uma descrição no repositório
2. ✅ Adicione topics/tags (ex: `python`, `audio`, `validation`, `ibm-tool`)
3. ✅ Configure branch protection (Settings → Branches)
4. ✅ Adicione colaboradores do time
5. ✅ Crie um projeto/board para tracking (opcional)
6. ✅ Configure GitHub Actions para CI/CD (opcional)

---

**Pronto!** Seu projeto agora está no IBM GitHub Enterprise e pode ser compartilhado com seu time! 🚀