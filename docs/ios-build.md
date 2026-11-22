# iOS pelo GitHub Actions

A execução de `iOS Simulator` usa um runner macOS ARM64 do GitHub, Ren’Py 8.5.3 e o complemento Renios oficial, ambos com SHA-256 fixado. O job compila a árvore da revisão selecionada e tenta instalar e abrir o jogo em um iPhone simulado. O artefato traz um ZIP com o `.app`, o SHA-256 e uma captura quando a inicialização no simulador termina.

A branch `build/ios` contém uma cópia rastreável dos arquivos de runtime da edição. O push nessa branch dispara o build. Quando o workflow estiver no `main` remoto, também poderá ser iniciado manualmente pelo menu Actions. O pacote é para simulador ARM64 e fica disponível por sete dias.

Para um iPhone físico, a compilação para dispositivo precisa de assinatura e provisionamento. Distribuir por TestFlight ou App Store exige o Apple Developer Program. Uma conta pessoal gratuita pode testar em dispositivo com Xcode e provisionamento temporário. Esses fluxos usam o projeto gerado pelo Ren’Py com identificador e equipe próprios, sem guardar certificados no Git. [Ren’Py para iOS](https://www.renpy.org/doc/html/ios.html) · [Apple Developer](https://developer.apple.com/help/account/basics/about-your-developer-account/)
