<div align="center">
  <img src="assets/banner.png" alt="Prompt Auxiliar" width="520" />

  <p>
    <a href="https://github.com/luanwolf/PromptAuxiliar/releases/latest"><img alt="Versão" src="https://img.shields.io/github/v/release/luanwolf/PromptAuxiliar?label=vers%C3%A3o&color=0078D4&style=flat-square" /></a>
    <img alt="Plataforma" src="https://img.shields.io/badge/Windows-10%20%7C%2011-0078D4?style=flat-square&logo=windows&logoColor=white" />
    <img alt="Python" src="https://img.shields.io/badge/Python-pywebview-3776AB?style=flat-square&logo=python&logoColor=white" />
    <img alt="PowerShell" src="https://img.shields.io/badge/PowerShell-5.1+-5391FE?style=flat-square&logo=powershell&logoColor=white" />
    <img alt="Winget" src="https://img.shields.io/badge/Winget-catálogo-2b3140?style=flat-square" />
  </p>
</div>

A manutenção do Windows num lugar só: scripts de limpeza e reparo, instalação de programas em lote pelo
Winget, remoção dos apps que vêm de fábrica, ajustes do sistema com um clique e alguns utilitários para baixar
vídeo e música e converter imagens. Tudo numa janela no visual do Windows 11, nos temas claro e escuro.

Feito por **Heyash**.

![Prévia do Prompt Auxiliar](assets/preview.png)

<p align="center">
  <img src="assets/winget.png" alt="Painel Winget" width="49%" />
  <img src="assets/tweaks.png" alt="Tweaks do Windows no tema claro" width="49%" />
</p>

## Começando

1. Abra o **PowerShell** (não precisa ser como administrador).
2. Cole o comando abaixo e aperte Enter:

   ```powershell
   irm "https://raw.githubusercontent.com/luanwolf/PromptAuxiliar/main/install.ps1" -OutFile "$env:TEMP\PromptAuxiliar-install.ps1"; powershell -NoProfile -ExecutionPolicy Bypass -File "$env:TEMP\PromptAuxiliar-install.ps1"
   ```

3. Quando terminar, o app abre sozinho. Das próximas vezes, use o atalho **Prompt Auxiliar** na Área de
   Trabalho ou no Menu Iniciar.

O instalador baixa o projeto para `%LOCALAPPDATA%\PromptAuxiliar`, instala as dependências do Python, cria a
pasta de dados em `C:\PromptAuxiliar` e os atalhos. Ele também define a política **RemoteSigned** só para o
seu usuário, para os scripts rodarem.

> [!NOTE]
> Precisa do **Python 3**. Se não tiver, o instalador abre o [python.org](https://www.python.org/downloads/) e
> espera você instalar. Depois é só responder `S` no mesmo terminal, sem rodar o comando de novo.

> [!TIP]
> Atualização: ao abrir, o app confere se tem versão nova no GitHub. Se tiver, o botão **Verificar
> atualização** fica azul e vira **Atualização disponível**. Clique, confirme, e o app fecha e se atualiza
> sozinho.

## O que dá pra fazer

### Scripts

Cada cartão roda um script PowerShell com confirmação antes, passos com OK ou ERRO e um resumo no final. O log
fica em `C:\PromptAuxiliar\logs`.

| Categoria | Scripts |
| --- | --- |
| Instalação | Atualizar programas pelo Winget, instalar o que estiver na pasta `softwares`, Visual C++ Runtimes |
| Limpeza | Temporários e lixeira, Limpeza de Disco, Ferramenta MRT, limpeza profunda (SFC e DISM) |
| Otimização | Aplicar os `.reg` da pasta `registros`, WinUtil do Chris Titus |
| Sistema | Reparar a rede, atalhos GodMode e BIOS, apps de inicialização, ativação |

Os scripts marcados como **Atenção** ou **Alto risco** pedem confirmação no app, e os de alto risco (KMS e
WinUtil) abrem um PowerShell como administrador.

### Painéis

| Painel | Detalhe |
| --- | --- |
| Winget | Mais de 120 programas separados por categoria. Marque os que quiser e instale todos de uma vez. Os que você já tem aparecem como **Instalado** |
| Debloat | Remove apps que vêm com o Windows 10 e 11 (Xbox, Bing, Clipchamp, Teams pessoal e outros). **Selecionar instalados** marca só o que existe no seu PC |
| Tweaks | 43 ajustes de barra de tarefas, Menu Iniciar, Explorador, privacidade e desempenho. O app mostra se cada um já está **Ativo** ou **Inativo** antes de você aplicar |

Passe o mouse em qualquer item para ver o que o programa ou o ajuste faz. **Salvar seleção** guarda o que você
marcou para a próxima vez.

### Utilitários

| Ferramenta | Detalhe |
| --- | --- |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | Baixa vídeo (MP4), só o áudio (MP3) ou a playlist inteira do YouTube e de vários outros sites |
| [spotdl](https://github.com/spotDL/spotify-downloader) | Baixa música ou playlist do Spotify em MP3 |
| [ImageMagick](https://imagemagick.org/) | Converte imagens entre JPG, PNG, WebP, GIF, PDF, ICO, AVIF e outros |

Se a ferramenta não estiver instalada, o app instala pelo Winget (ou pelo pip) antes de usar.

## Dicas do dia a dia

- **Instalar seus próprios programas:** coloque os `.exe`, `.msi` ou atalhos em `C:\PromptAuxiliar\softwares`
  e rode o script _Instalar da pasta Software_.
- **Aplicar seus `.reg`:** coloque os arquivos em `C:\PromptAuxiliar\registros` e rode _Aplicar ajustes de
  registro_.
- **Debloat sem susto:** OneDrive, Edge e Microsoft Store ficam na categoria _Revisar antes de remover_ e vêm
  desmarcados. Remover o Edge pode quebrar o WebView2, que é o que desenha a janela deste app.
- **Tema:** o botão de sol ou lua no topo troca entre claro e escuro, e o app lembra da escolha.
- **Logs:** _Pasta de dados e logs_, no rodapé do menu, abre `C:\PromptAuxiliar`.

> [!IMPORTANT]
> Scripts de registro, ativação e debloat mexem no sistema. Use por sua conta e risco e leia a descrição antes
> de confirmar.
>
> Achou um bug? Abra uma [issue](https://github.com/luanwolf/PromptAuxiliar/issues) com os passos, um print e
> o log de `C:\PromptAuxiliar\logs`.

## Desinstalar

Clique em **Excluir Prompt Auxiliar** no rodapé do menu. O app mostra as pastas que serão apagadas, remove os
atalhos e fecha.

## Desenvolvimento

<details>
<summary>Rodar, editar e publicar o projeto</summary>

### Rodando

```powershell
pip install -r requirements.txt
python main.py
```

Rodando de um clone com `.git`, o app só verifica atualização e nunca substitui arquivos.

### Textos e catálogos

| Arquivo | O que tem |
| --- | --- |
| `app/data/ui_strings.json` | Todos os textos da interface |
| `app/data/winget_catalog.json` | Programas do painel Winget |
| `app/data/debloat_catalog.json` | Apps do painel Debloat |
| `app/data/tweaks_catalog.json` | Tweaks, com o comando de detecção e o de aplicação |
| `scripts/catalog_tooltip_texts.py` | Descrições que aparecem ao passar o mouse nos painéis |

Depois de mudar as descrições, gere os catálogos de novo:

```powershell
python scripts/build_catalog_tooltips.py
python scripts/enrich_catalog_tooltips.py
```

Os IDs do Winget precisam funcionar em `winget install --id <ID>` e `winget uninstall --id <ID>`.

### Imagens do README

```powershell
python scripts/build_readme_images.py
```

Abre a interface real num servidor local, com os dados reais dos catálogos, e tira os prints pelo Edge em modo
headless. Só as chamadas de leitura chegam à API, então nada é instalado ou alterado.

### Publicando uma versão

1. Suba `APP_VERSION` em `app/config.py`. É esse número que o app compara para avisar de atualização.
2. Faça commit e push na `main`.
3. Crie a release: `gh release create vX.Y.Z --title "Prompt Auxiliar X.Y.Z" --notes "o que mudou"`.

### Estrutura

```text
app/
  api.py              # ponte entre a interface e o Python
  config.py           # APP_VERSION e constantes
  panels.py           # Winget e Debloat
  tweaks.py           # detecção e aplicação dos tweaks
  runner.py           # roda os scripts .ps1
  updater.py          # verificação de atualização
  webview_app.py      # abre a janela (WebView2)
  data/               # catálogos e textos
scripts/
  _ui.ps1             # visual compartilhado dos scripts
  *.ps1               # scripts de manutenção e utilitários
  build_*.py          # geradores de catálogo e de imagens
web/
  index.html
  css/app.css         # visual Fluent (Windows 11)
  js/                 # app, painéis, tweaks e utilitários
  assets/             # ícone (svg, png, ico)
assets/               # banner e prints do README
main.py               # entrada
install.ps1, win.ps1  # instalador e atualizador
```

### Pasta de dados

```text
C:\PromptAuxiliar\
  panels.json         # seleções salvas dos painéis
  softwares\          # instaladores para o script de instalação
  registros\          # arquivos .reg
  logs\               # logs dos scripts e tweaks
```

</details>

<details>
<summary>Histórico de versões</summary>

| Versão | Destaques |
| --- | --- |
| **2.9.1** | Botão **Excluir Prompt Auxiliar** volta a ficar vermelho; README com banner e prints |
| **2.9.0** | Visual no estilo Windows 11, temas claro e escuro, ícone novo, textos reescritos e menu lateral sem ícones |
| **2.8.2** | Corrige o bootstrap do IRM e prioriza o Python 3 mais recente |
| **2.8.1** | `install.ps1` sem BOM, corrigindo o erro no `irm \| iex` |
| **2.8.0** | Instalador `irm` salva o script num arquivo temporário; correção no fluxo de atualização |
| **2.7.19** | Atalhos recarregam o ícone depois da troca do `.ico`; botão **Sites suportados** no yt-dlp |
| **2.7.18** | Textos da interface em `ui_strings.json`; Tweaks sem piscar janela do CMD na detecção |
| **2.7.17** | Ícone do app na barra de tarefas e atalhos com reparo automático |
| **2.7.16** | Acentos no terminal; utilitário ImageMagick |
| **2.7.13 a 2.7.15** | Utilitários yt-dlp e spotdl, com grade e lista |
| **2.7.6 a 2.7.12** | Verificação de atualização na abertura, logs em `C:\PromptAuxiliar\logs`, Tweaks com UAC |
| **2.7.0** | Painel Tweaks e scripts `.ps1` com visual padronizado |

</details>
