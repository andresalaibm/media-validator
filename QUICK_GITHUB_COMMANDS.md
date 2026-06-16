# 🚀 Comandos Rápidos - GitHub Enterprise

## 📝 Resumo para Push no IBM GitHub

### 1️⃣ Configurar Git (uma vez)
```bash
git config --global user.name "Seu Nome"
git config --global user.email "seu.email@ibm.com"
```

### 2️⃣ Criar Repositório no IBM GitHub
1. Acesse: https://github.ibm.com
2. Clique em "+" → "New repository"
3. Nome: `media-validator`
4. Visibility: **Internal**
5. **NÃO** marque "Initialize with README"
6. Clique em "Create repository"

### 3️⃣ Conectar e Fazer Push
```bash
cd /Users/andresala/Desktop/media_validator

# Adicionar remote (substitua SEU-USERNAME)
git remote add origin git@github.ibm.com:SEU-USERNAME/media-validator.git

# Verificar
git remote -v

# Fazer push
git push -u origin main
```

### 4️⃣ Compartilhar com o Time
- URL: `https://github.ibm.com/SEU-USERNAME/media-validator`
- Settings → Collaborators → Add people/teams

---

## 📚 Documentação Completa
Para instruções detalhadas, veja: [GITHUB_SETUP_GUIDE.md](GITHUB_SETUP_GUIDE.md)

## 🔑 Configurar SSH (Recomendado)
```bash
# Gerar chave
ssh-keygen -t ed25519 -C "seu.email@ibm.com"

# Adicionar ao agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Copiar chave pública
cat ~/.ssh/id_ed25519.pub

# Adicionar em: https://github.ibm.com/settings/keys
```

## 🔄 Comandos do Dia a Dia
```bash
# Ver status
git status

# Adicionar mudanças
git add .

# Commit
git commit -m "Descrição das mudanças"

# Push
git push origin main

# Pull (atualizar)
git pull origin main
```

## ✅ Checklist Antes do Push
- [ ] Remover credenciais e dados sensíveis
- [ ] Verificar .gitignore está correto
- [ ] Testar se o código funciona
- [ ] Documentação está atualizada
- [ ] Commit message é descritivo

---

**Status Atual**: ✅ Repositório Git inicializado e pronto para push!