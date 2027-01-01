# Persona 5 Royal • 1.0.1

Launcher Android independente em português brasileiro para o port de Persona 5 Royal. **APK modificado pelo Hunterlps.**

[Baixar o APK e consultar a versão](https://github.com/Lucas-lps1909/P5R-Hunterlps-PTBR/releases/tag/v1.0.1) · [Projeto de Brandon](https://github.com/Brandon04Gonzalez/p5r-android) · [Licença MIT](LICENSE) · [Avisos de terceiros](THIRD_PARTY_NOTICES.md)

## Novidades da versão 1.0.1

O aplicativo aparece no Android como **Persona 5 Royal**. O novo ícone traz uma máscara de baile. O menu ganhou abas numeradas, seções com recortes diagonais, retícula e um painel com a resolução e o limite de FPS configurados. Os números mostram os ajustes escolhidos, sem medir o desempenho ao vivo.

## Menu

| Aba | O que você encontra |
| --- | --- |
| Início | Status, seleção do jogo, chaves e idioma dos textos do jogo base |
| Imagem | Resolução, filtros, sombras, qualidade e limite de FPS |
| Controles | Botões virtuais, posição, sensibilidade e controle físico |
| Arquivos | Atalho, jogos salvos, tradução CPK, driver, diagnóstico e créditos |

O botão principal fica visível ao navegar e indica a próxima ação. Ao mudar uma opção, o launcher atualiza o botão selecionado e, quando necessário, o controle de qualidade das sombras. Antes ele percorria toda a interface e atualizava os 19 botões. Essa otimização do menu não implica aumento de FPS no jogo.

## Antes de instalar

Requer Android 10 ou superior, ARM64 e Vulkan 1.1. O pacote `io.github.hunterlps.p5r` instala separadamente. Faça backup dos jogos salvos antes de abrir. As edições podem compartilhar a pasta externa `Persona 5 Royal` e as configurações. Você pode precisar selecionar os arquivos novamente. O launcher pede acesso a todos os arquivos para ler os dados do jogo.

O português é do launcher. A tradução de diálogos e legendas é separada. O APK não fornece jogo, chaves, firmware ou pacote de tradução. Use sua própria cópia compatível. Esta versão segue a base de Brandon v0.5.13. Recursos exclusivos do launcher anterior a20-fix1, como papéis de parede animados, não fazem parte desta base.

## Código e compilação

A edição 1.0.1 usa os sete arquivos Java, `icons.zip` e `build-release.py`. Os arquivos `launcher.zip` e `build.py` na raiz do GitHub pertencem à edição anterior em Smali. Para compilar a edição atual, use o código da tag v1.0.1.

Use Python 3.10+, JDK 17 no PATH, [Apktool 2.11.1](https://github.com/iBotPeaches/Apktool/releases/tag/v2.11.1), android.jar da API 35, D8 do R8 8.7.18 e o [p5r.apk da versão v0.5.13](https://github.com/Brandon04Gonzalez/p5r-android/releases/tag/v0.5.13).

```sh
python build-release.py p5r.apk apktool.jar android.jar r8.jar
zipalign -f 4 Hunterlps-unsigned.apk aligned.apk
apksigner sign --ks ../sua-chave.jks --out Hunterlps.apk aligned.apk
apksigner verify --verbose Hunterlps.apk
```

O script confere o SHA-256 do APK base, compila o launcher e preserva as sete bibliotecas ARM64 da versão de Brandon. Para consultar o código nativo, veja a [revisão de origem](https://github.com/Brandon04Gonzalez/p5r-android/tree/6a0a13b9af5df3b5dc45d9d5b61bad7f78e3df4e). Os avisos acompanham o APK em `assets/`. A assinatura da distribuição fica separada dos fontes.

Validação da versão distribuída • compilação, alinhamento, assinatura, comparação das bibliotecas e testes de localização. A execução em aparelho Android ainda não foi testada.

## Créditos

Copyright (c) 2026 BelmanteGu e Brandon, conforme o arquivo LICENSE. Port de Persona 5 Royal para Android por Brandon. Adaptação da interface, revisão PT-BR e identidade visual desta edição por Hunterlps. O jogo pertence à ATLUS e à SEGA. Projeto de fãs sem afiliação oficial com ATLUS, SEGA ou Nintendo.
