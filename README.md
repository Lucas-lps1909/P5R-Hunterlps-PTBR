# P5R Hunterlps • PT-BR

Personalização do launcher Android de Persona 5 Royal, baseada na versão `0.5.13-launcher-a20-fix1`. Interface em português brasileiro, menus simplificados, ícone de raposa e tema em vermelho, preto e dourado.

**APK modificado pelo Hunterlps** · Jogo original da ATLUS · Launcher base P5R Recomp.

## Código editável

O diretório `launcher/` contém a representação Smali e os recursos recuperados com Apktool. Se você baixou o repositório com `launcher.zip`, extraia esse arquivo ao lado de `build.py` para obter a mesma estrutura.

| Arquivo | Função |
| --- | --- |
| `launcher/smali/io/github/p5rrecomp/Launcher.smali` | Menus, mensagens, ajustes e créditos |
| `Lang.smali` | Idioma e tabela de traduções |
| `P5Theme.smali` e `P5BackgroundView.smali` | Cores e fundo |
| `ControlsEditor.smali` e `ImportActivity.smali` | Editor de controles e preparação |
| `launcher/res/` | Ícones, cores e estilos Android |
| `launcher/AndroidManifest.xml` | Atividades, permissões e identificador |
| `build.py` | Montagem e validação do APK sem assinatura |

Os arquivos Smali ficam no mesmo pacote. O APK fornecido contém código compilado. Os fontes originais Java, Kotlin e C++ não estão disponíveis. A tradução cobre o launcher. Diálogos e legendas dependem dos dados externos do jogo.

## Como compilar

Use Python 3.10 ou superior, Java 17 e [Apktool 2.11.1](https://github.com/iBotPeaches/Apktool/releases/tag/v2.11.1). Salve o APK original e o JAR fora do repositório. Execute na pasta deste README, ajustando os caminhos.

```sh
python build.py "../Persona 5 Royal 0.5.13-launcher-a20-fix1.apk" "../apktool_2.11.1.jar"
```

O script confere o SHA-256 da base, recupera sete bibliotecas ARM64 em uma pasta temporária e gera `dist/Hunterlps-unsigned.apk`. Para indicar outro executável Java, acrescente `--java "caminho/para/java"`.

Para instalar, alinhe e assine com sua própria chave usando Android SDK Build Tools. Mantenha a chave em local seguro e use a mesma nas próximas versões.

```sh
zipalign -f 4 dist/Hunterlps-unsigned.apk dist/aligned.apk
apksigner sign --ks ../minha-chave.jks --out dist/Hunterlps.apk dist/aligned.apk
apksigner verify --verbose dist/Hunterlps.apk
```

## Verificação e limites

A recompilação limpa reproduziu o conteúdo de cada entrada do APK antes da assinatura. O teste de execução em celular permanece pendente. A base exige Android 10 ou superior, ARM64 e Vulkan 1.1. Ela solicita acesso a todos os arquivos e mantém o modo de depuração original. Faça backup dos dados antes de substituir uma versão com assinatura diferente.

O projeto exclui o APK original, as bibliotecas nativas, os arquivos do jogo, as chaves e as credenciais. Os componentes de terceiros continuam sujeitos às respectivas licenças.
