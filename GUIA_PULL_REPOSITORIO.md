# Guia: Como Puxar (Pull) o Repositório

## Situação Atual

Seu repositório local está sem remote configurado. Você precisa conectar a um repositório remoto (GitHub, GitLab, etc.) para fazer pull.

## Opções

### Opção 1: Conectar a um Repositório Remoto Existente

Se você já tem um repositório no GitHub/GitLab e quer conectar:

```bash
# 1. Adicionar o remote
git remote add origin https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git

# 2. Verificar
git remote -v

# 3. Buscar informações do remoto
git fetch origin

# 4. Ver branches disponíveis
git branch -a

# 5. Fazer pull (se houver uma branch main/master no remoto)
git pull origin main
# ou
git pull origin master
```

### Opção 2: Clonar um Repositório Existente

Se você quer clonar um repositório em outro local:

```bash
# 1. Navegar para onde quer clonar
cd C:\caminho\para\onde\quer\clonar

# 2. Clonar o repositório
git clone https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git

# 3. Entrar na pasta clonada
cd SEU_REPOSITORIO
```

### Opção 3: Fazer Pull Após Configurar Remote

Se você já configurou o remote anteriormente:

```bash
# 1. Verificar remotes
git remote -v

# 2. Buscar atualizações
git fetch origin

# 3. Fazer pull da branch main
git pull origin main

# Ou configurar tracking e fazer pull simples
git branch --set-upstream-to=origin/main main
git pull
```

## Comandos Úteis

### Verificar Status
```bash
git status
git remote -v
git branch -a
```

### Buscar sem Mesclar
```bash
git fetch origin
```

### Fazer Pull com Rebase
```bash
git pull --rebase origin main
```

### Ver Diferenças Antes do Pull
```bash
git fetch origin
git log HEAD..origin/main
git diff HEAD..origin/main
```

## Exemplo Completo

```bash
# 1. Adicionar remote (substitua pela URL do seu repositório)
git remote add origin https://github.com/gustavoc5/gerador-grafos.git

# 2. Verificar
git remote -v

# 3. Buscar informações
git fetch origin

# 4. Ver o que tem no remoto
git branch -r

# 5. Fazer pull
git pull origin main
```

## Resolver Conflitos

Se houver conflitos ao fazer pull:

```bash
# 1. Ver arquivos em conflito
git status

# 2. Resolver conflitos manualmente nos arquivos

# 3. Adicionar arquivos resolvidos
git add arquivo_resolvido.py

# 4. Finalizar merge
git commit
```

## Notas Importantes

1. **Autenticação**: Você precisa estar autenticado (token, SSH, etc.)
2. **Primeira vez**: Se o repositório remoto estiver vazio, você fará push, não pull
3. **Branch padrão**: Pode ser `main` ou `master`, verifique no GitHub
