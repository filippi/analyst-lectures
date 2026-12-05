# Da coluna seca ao pirocúmulo

O fumo torna visível a corrente ascendente sobre o incêndio muito antes de se formar uma nuvem. Parte do ar em ascensão atinge a saturação? Onde aparecem as primeiras gotículas? Três etapas conduzem de uma hipótese baseada no perfil atmosférico a um diagnóstico no incêndio.

## Antes · Até onde pode subir a coluna?

**Coluna seca.** O fogo aquece o ar. A pressão comparável, a mistura quente é menos densa do que o ar envolvente e sobe por flutuabilidade. «Seca» significa aqui **não saturada**. Contém vapor de água e partículas de fumo. Ao subir, expande-se, arrefece e incorpora ar exterior. Uma camada estável pode travar a ascensão. O vento pode inclinar a coluna e favorecer a sua diluição. Mesmo uma coluna alta e turbulenta pode permanecer seca e levantar partículas incandescentes. [Lareau e Clements, 2017](bibliographie.md#r18) · [Moisseeva e Stull, 2021](bibliographie.md#r19)

**Passagem a pyroCu.** Se a mistura conservar flutuabilidade suficiente para atingir a saturação, a temperatura atinge o ponto de orvalho. Parte do vapor condensa em gotículas e podem crescer torres de nuvem acima do fumo. A condensação liberta calor latente e abranda o arrefecimento do ar ascendente. A evolução depende da alimentação da coluna, do cisalhamento do vento, da estabilidade e da humidade do ar incorporado. Um pyroCu pode manter pouco desenvolvimento vertical ou dissipar-se. [Estudo dos incêndios Bald e Rocky](bibliographie.md#r20) · [Papel da humidade](bibliographie.md#r45) · [Definição de *flammagenitus*, OMM](https://cloudatlas.wmo.int/en/flammagenitus.html)

Na sondagem, localizar as camadas secas, húmidas e estáveis e observar como varia o vento com a altura. O nível de condensação por levantamento (LCL) é calculado para uma parcela elevada a partir do seu nível inicial. Nos incêndios Bald e Rocky, o nível de condensação convectiva (CCL) aproximou melhor a base da nuvem observada do que o LCL de superfície. Ambos são referências ambientais. A mistura que sobe sobre o incêndio tem temperatura e humidade próprias. [Lareau e Clements, 2016](bibliographie.md#r20)

## Animação · Acompanhar a mesma corrente ascendente

<video controls playsinline preload="none" poster="../assets/figures/panache_pyrocu.png" src="../assets/figures/panache_pyrocu.mp4" aria-label="Corte animado da coluna seca e das primeiras gotículas no nível onde a temperatura atinge o ponto de orvalho"></video>

**À esquerda**, o fumo cinzento mostra a ascensão sobre o foco. **À direita**, a linha ocre acompanha a temperatura *T* da mistura ascendente e o tracejado azul o seu ponto de orvalho *Td*. Na primeira pausa, as curvas continuam afastadas. Se a ascensão terminasse ali, a coluna permaneceria seca. Onde se encontram, a linha horizontal marca a base da condensação. Acima, a linha verde acompanha a ascensão saturada e surge um cúmulo. [Imagem estática](../assets/figures/panache_pyrocu.png) · [Vídeo MP4](../assets/figures/panache_pyrocu.mp4) · [Código Python da animação](https://github.com/filippi/analyst-lectures/blob/main/animations/panache_pyrocu.py)

A parcela idealizada parte de *T* = 34 °C e *Td* = 14 °C. Na fase seca impõem-se diminuições de 9,8 e 1,8 °C/km. A diferença inicial de 20 °C anula-se **a 2,5 km acima da fonte neste exemplo**. Depois da saturação usa-se um gradiente ilustrativo de 5,8 °C/km. O esquema omite a incorporação de ar e o cisalhamento, variáveis em condições reais. A sondagem de Bordéus-Mérignac usada para Saumos é apresentada abaixo.

## Durante · O que observar e por que ordem?

| Pergunta | Instrumento e interpretação | Decisão possível |
|---|---|---|
| O perfil sugere que a coluna pode atingir a saturação? | **Sondagem a barlavento** e perfil previsto junto ao incêndio. Comparar horas, camadas secas, vento e níveis de condensação estimados. | Considerar a ascensão seca e, se a coluna subir o suficiente, um cenário de pyroCu. O balão afasta-se do local de lançamento ao subir. |
| A nuvem forma-se na coluna? | **Observação visual, fotografias ou vídeos datados e orientados.** Procurar em imagens sucessivas torres de contornos definidos que se renovam no topo do fumo. Um segundo ângulo ajuda a excluir um cúmulo comum em segundo plano. | O crescimento de uma nuvem ligada ao foco no espaço e no tempo sustenta a passagem a pyroCu. Um topo de fumo claro ou arredondado, por si só, permanece ambíguo. |
| O topo evolui com o foco? | **Satélite geoestacionário.** Animar as imagens diurnas no visível, comparar textura e movimento com as nuvens vizinhas e examinar a evolução da temperatura de brilho no infravermelho. Situar o topo em relação ao foco tendo em conta a paralaxe. | A continuidade entre imagens reforça a atribuição. Uma deteção térmica localiza a atividade do fogo. Uma única passagem polar mostra a forma em detalhe, mas deixa em aberto a hora de início. |
| A coluna também sobe nos volumes de radar? | **Radar a várias elevações.** Acompanhar a extensão e a trajetória dos ecos sobre o incêndio. Cinzas e detritos podem dominar o sinal mesmo quando já se formam pequenas gotículas. | O radar descreve a estrutura vertical. O eco mais alto ou uma correlação polarimétrica baixa não bastam para identificar a primeira condensação. |
| Que efeito chega ao perímetro? | **Estações, observações de campo e perímetros sucessivos.** Comparar o vento e a deslocação da frente antes e depois do sinal da nuvem, setor a setor. | Documentar separadamente uma mudança de vento, uma aceleração ou uma projeção de fogo. O aparecimento de pyroCu por si só não demonstra uma rajada descendente, um foco secundário ou uma trovoada. |

[Capítulo sobre instrumentos](instruments.md) · [Observações de uma coluna e das suas correntes descendentes](bibliographie.md#r51)

## Depois · Reconstituir Saumos em 24 de julho de 2026

**1. O que a atmosfera ambiente permitia.** O balão de Bordéus-Mérignac foi lançado às **11:15 UTC (13:15 locais)**. Entre 1 000 e 1 250 m de altitude, a mediana de *T − Td* foi de **40,4 °C** em 22 níveis. Entre 2 750 e 3 000 m desceu para **11,6 °C** em 24 níveis. A incorporação de ar da primeira camada poderia diluir fortemente a coluna. O ar da segunda estava mais próximo da saturação. Permanecem incertas a intensidade da corrente ascendente, a quantidade de ar incorporado e a altura atingida. Esta é uma leitura retrospetiva do perfil disponível naquele dia. [Ascensão original, Météo-France, estação OMM 07510, ciclo nominal das 12 UTC](https://meteofrance.s3.sbg.io.cloud.ovh.net/data/OBS/RS/2026/07/24/07510.2026072412.json)

![Sondagem de Mérignac. As curvas afastam-se claramente entre 1 e 1,5 km e aproximam-se perto dos 3 km.](../assets/saumos/merignac-20260724.svg)

**Leitura do perfil observado.** As curvas descrevem **o ar atravessado pelo balão**. A altitude geopotencial é referida ao nível do mar. Cada ponto é a mediana das medições de subida numa camada de 250 m. A tabela inclui a mediana das diferenças calculadas nível a nível. [Dados do gráfico](../assets/saumos/merignac-20260724.csv) · [Cálculo e gráfico em Python](https://github.com/filippi/analyst-lectures/blob/main/animations/profil_saumos.py)

**2. O que se observou sobre o incêndio.** Na imagem Aqua/MODIS do dia 24, a baía de Arcachon aparece em baixo e o estuário da Gironda à direita. Para norte a partir da baía distingue-se uma coluna de relevo marcado que se estende para noroeste. A imagem diária documenta a sua forma. No acompanhamento público dessa tarde, um observador identificou expressamente um topo de pyroCu nas imagens visíveis às **15:00 UTC (17:00 locais)**. É a hora do relato. A animação geoestacionária permite reconstituir a sequência anterior. [Observação com hora registada](https://forums.infoclimat.fr/f/topic/61034-incendies-2026/?page=35#comment-4117693) · [Sequência do Meteosat-12 de 24 de julho, EUMETSAT](https://www.youtube.com/watch?v=AW3CACTOmnw)

![Gironda vista pelo Aqua em 24 de julho de 2026. O fumo estende-se para noroeste e destaca-se um topo em crescimento a norte da baía de Arcachon. Norte para cima.](../assets/saumos/aqua-20260724.jpg)

Imagem em cor natural, refletância corrigida MODIS/Aqua, NASA EOSDIS GIBS. Extensão de 1,85° O a 0,38° O e de 44,38° N a 45,42° N. Norte para cima. A data identifica o mosaico diário. [Descarregar a imagem com o enquadramento original](https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi?SERVICE=WMS&VERSION=1.1.1&REQUEST=GetMap&LAYERS=MODIS_Aqua_CorrectedReflectance_TrueColor&STYLES=&SRS=EPSG:4326&BBOX=-1.85,44.38,-0.38,45.42&WIDTH=750&HEIGHT=750&FORMAT=image/jpeg&TIME=2026-07-24)

**3. Diagnóstico da sequência.** A sondagem permitia considerar uma ascensão seca seguida de condensação se a coluna conservasse flutuabilidade suficiente. As imagens e o relato sustentam a **presença de um pyroCu nessa tarde**. Estas fontes deixam indeterminados o minuto da primeira condensação, a altura real da base e o contributo da nuvem para o avanço do incêndio. Na reconstituição, registar separadamente o lançamento, cada aquisição e a hora em que foi formulado o diagnóstico.
