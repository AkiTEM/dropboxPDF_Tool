# 🤝 Guia de Contribuição

Obrigado por considerar contribuir com o **Dropbox PDF Tool**! 

Este documento fornece diretrizes para contribuir com o projeto.

---

## 📋 Como Contribuir

### 1️⃣ Fork e Clone

```bash
# Fork o projeto no GitHub
# Clone seu fork
git clone https://github.com/seu-usuario/dropboxPDF_Tool.git
cd dropboxPDF_Tool
```

### 2️⃣ Configure o Ambiente

```bash
# Instale as dependências
pip install -r requirements.txt

# Configure o upstream
git remote add upstream https://github.com/AkiTEM/dropboxPDF_Tool.git
```

### 3️⃣ Crie uma Branch

```bash
# Atualize seu main
git checkout main
git pull upstream main

# Crie uma branch para sua feature
git checkout -b feature/nome-da-feature
```

### 4️⃣ Faça suas Alterações

- Siga o estilo de código existente
- Comente código complexo
- Teste suas alterações localmente
- Compile e teste o executável:
  ```bash
  python build_safe.py
  ```

### 5️⃣ Commit suas Mudanças

Use mensagens de commit descritivas seguindo o padrão:

```bash
# Padrão: <tipo>: <descrição curta>
git commit -m "Add: funcionalidade de preview de arquivos"
git commit -m "Fix: erro ao converter PDFs grandes"
git commit -m "Update: melhorias na interface do drag & drop"
```

**Tipos de Commit:**
- `Add:` Nova funcionalidade
- `Fix:` Correção de bug
- `Update:` Atualização de código existente
- `Doc:` Atualização de documentação
- `Refactor:` Refatoração sem mudança de funcionalidade
- `Test:` Adição ou correção de testes
- `Style:` Mudanças de formatação/estilo

### 6️⃣ Push e Pull Request

```bash
# Push para seu fork
git push origin feature/nome-da-feature

# Abra um Pull Request no GitHub
```

**No Pull Request, inclua:**
- Descrição clara do que foi alterado
- Motivo da mudança
- Screenshots (se aplicável)
- Issues relacionadas (se houver)

---

## 🧪 Testando

Antes de enviar seu PR, teste:

### Teste Local (Script)
```bash
python app.py
```

### Teste Compilado
```bash
python build_safe.py
dist\DropboxPDF_Tool.exe
```

### Checklist de Testes
- [ ] Aplicação inicia sem erros
- [ ] Upload de arquivos funciona
- [ ] Conversão JPG→PDF funciona
- [ ] Atualização de token funciona
- [ ] Interface responde corretamente
- [ ] Executável compila sem erros

---

## 📝 Padrões de Código

### Python

```python
# Use docstrings para funções
def minha_funcao(param):
    """
    Descrição breve da função.
    
    Args:
        param (str): Descrição do parâmetro
        
    Returns:
        bool: Descrição do retorno
    """
    pass

# Use type hints quando possível
def processar_arquivo(caminho: str) -> bool:
    pass

# Nomes descritivos
upload_button = Button(...)  # ✅ Bom
btn = Button(...)            # ❌ Evite
```

### Formatação

- **Indentação**: 4 espaços (sem tabs)
- **Linha máxima**: 100 caracteres (preferencial)
- **Imports**: Organize por: stdlib → third-party → local
- **Comentários**: Português ou inglês, consistentes

---

## 🐛 Reportando Bugs

Ao reportar bugs, inclua:

1. **Versão**: Qual versão do executável/código?
2. **Sistema**: Windows 10/11? Python version?
3. **Descrição**: O que aconteceu vs o que era esperado?
4. **Reprodução**: Passos para reproduzir o erro
5. **Logs**: Copie mensagens de erro (se houver)
6. **Screenshots**: Quando aplicável

---

## 💡 Sugerindo Funcionalidades

Para sugerir novas funcionalidades:

1. **Verifique** issues existentes
2. **Descreva** a funcionalidade claramente
3. **Justifique** por que seria útil
4. **Exemplos** de uso (se possível)

---

## ❌ O Que NÃO Fazer

- ❌ Commitar tokens ou senhas
- ❌ Incluir arquivos binários grandes
- ❌ Fazer PRs de múltiplas funcionalidades não relacionadas
- ❌ Modificar arquivos de build sem necessidade
- ❌ Ignorar erros de linting/formatação

---

## ✅ Código de Conduta

- Seja respeitoso e profissional
- Aceite críticas construtivas
- Foque no que é melhor para o projeto
- Ajude outros contribuidores

---

## 📞 Dúvidas?

- Abra uma **Discussion** no GitHub
- Envie email para: santos.rafaelgomes@gmail.com
- Confira a [documentação](README.md)

---

**Obrigado por contribuir! 🎉**
