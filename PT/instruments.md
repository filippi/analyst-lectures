# Instrumentos, medições e produtos

Abrir a ficha do incêndio no **Tabula Caloris** e associar o seu identificador único ao nome habitual do fogo. O identificador corresponde a um conjunto de pontos quentes próximos no espaço e no tempo. Em Saumos, dois instrumentos respondem a perguntas complementares. Onde deteta o satélite atividade no solo e até que altitude deteta o radar partículas sobre esse setor? [Mapa de eventos](https://forefire.univ-corse.fr/tabula-caloris/index.html?view=map) · [Ficha de Saumos](https://forefire.univ-corse.fr/tabula-caloris/event.html?AYTdsIBqYKA)

<a id="tabula-caloris"></a>

## Abrir e acompanhar um evento no Tabula Caloris

1. **Detetar nova atividade térmica.** Selecionar o período e o setor no mapa. Verificar a hora de aquisição, o sensor e as deteções anteriores. A primeira deteção data o primeiro sinal visível para esse sensor. Uma passagem tardia, uma nuvem ou uma fonte de calor industrial podem alterar a interpretação.
2. **Identificar o agrupamento.** Abrir a ficha do grupo de pontos e guardar em conjunto o nome do incêndio, o identificador do Tabula Caloris e a ligação. Na aquisição seguinte, verificar se os pontos prolongam a atividade acompanhada ou desenham um foco distinto. Se dois grupos se fundirem, conservar a correspondência entre as chaves.
3. **Relacionar os restantes dados.** Usar a referência na cronologia. Para cada volume de radar, sondagem, observação do perímetro ou previsão, registar a fonte, o setor e a hora UTC. Uma sondagem a barlavento pode descrever o ar que alimenta o fogo enquanto o topo do eco se desloca para sotavento. Explicitar a ligação física que justifica cada associação.

**Exemplo verificável · Saumos, Gironda, julho de 2026.** O arquivo indica que a chave histórica `87184dc05ffffff_8201a9964400` foi fundida. A chave de destino é `87184ddb0ffffff_8201a9828000`, apresentada como **AYTdsIBqYKA**. A ficha permite retomar o mesmo evento em sessões sucessivas. Para 24 de julho, o capítulo sobre o pyroCu fornece a sondagem e as imagens a confrontar com os pontos quentes. [Ficha do evento](https://forefire.univ-corse.fr/tabula-caloris/event.html?AYTdsIBqYKA) · [Correspondência entre chaves no arquivo público](https://forefire.univ-corse.fr/tabula-caloris/stfyhotspot.php?api=resolve&key=87184dc05ffffff_8201a9964400&db=ARCH) · [Reconstituição de 24 de julho](panache-pyrocu.md)

<a id="satellites"></a>

## Satélites · Da radiância ao acompanhamento do incêndio

*Térmico* designa uma gama de comprimentos de onda. *Geoestacionária* e *polar* descrevem órbitas. O sensor FCI do Meteosat observa frequentemente o mesmo setor, o que ajuda a datar uma reativação. Uma passagem do VIIRS em órbita polar pode separar focos próximos graças à sua menor pegada no terreno. Ao comparar duas vistas, conservar as horas, as dimensões dos píxeis e a nebulosidade. [Produtos MTG-FCI da EUMETSAT](https://user.eumetsat.int/resources/user-guides/mtg-fci-l2-fir-data-guide) · [Produtos de fogo ativo do NASA FIRMS](https://firms.modaps.eosdis.nasa.gov/active_fire/)

| Etapa da análise | O que se obtém | Pergunta a colocar |
|---|---|---|
| **Medição instrumental** | O sensor mede radiação em várias bandas. Após a calibração e a geolocalização, obtêm-se radiâncias por píxel. O visível mostra a forma da coluna durante o dia. O infravermelho regista a radiação do solo ou do topo da nuvem, consoante a cena. | O sensor vê o foco através da atmosfera ou sobretudo a nuvem que o oculta? |
| **Primeiro produto · ponto quente e FRP** | O algoritmo deteta uma anomalia térmica. Para um píxel de fogo válido, a **potência radiativa do fogo** (FRP, MW) é estimada pelo excesso de radiância no infravermelho médio relativamente ao fundo local, tendo em conta a área do píxel. A qualidade depende do fundo, das nuvens e da saturação do sensor. | O produto fornece apenas uma deteção ou também a FRP e a sua incerteza? Durante uma lacuna de observação a atividade permanece desconhecida. |
| **Segundo produto · evento Tabula Caloris** | Agrupam-se e identificam-se os pontos quentes sucessivos. A ficha permite recuperar as aquisições, acompanhar as reativações por setor e examinar a evolução da atividade radiativa do evento. | Trata-se de uma extensão do grupo, de um foco próximo ou de uma melhoria da visibilidade? Verificar nas imagens e, se possível, no terreno. |

Estas etapas descrevem a sequência da análise no curso. Os distribuidores usam os seus próprios níveis de processamento. O **FCI L2 FIR** classifica os píxeis de acordo com a probabilidade de fogo. O **MTG FRP-Pixel** do LSA SAF fornece potência radiativa. Somar as FRP de píxeis distintos da mesma aquisição permite estimar a potência radiativa detetada naquele instante. A envolvente dos pontos ou a sua deslocação entre duas imagens é uma aproximação espacial a confrontar com os perímetros de campo. [LSA SAF, MTG Fire Radiative Power](https://lsa-saf.eumetsat.int/en/data/products/fire-products/mtfrp/) · [EUMETSAT, FCI L2 FIR](https://user.eumetsat.int/resources/user-guides/mtg-fci-l2-fir-data-guide) · [Paugam et al., pré-publicação sobre o seguimento de eventos com o FET](https://arxiv.org/abs/2606.06016)

<a id="radar-et-foudre"></a>

## Radar · Acompanhar a ascensão da coluna

O radar emite impulsos e recebe o sinal retrodisperso pelas partículas. Para cada distância, azimute e elevação obtêm-se a refletividade horizontal **Z** (dBZ), a velocidade radial Doppler, a refletividade diferencial **ZDR** (dB) e o coeficiente de correlação **ρHV**. Localizar os ecos em relação aos pontos quentes e ao vento em altitude e comparar varrimentos sucessivos. [Observações polarimétricas de colunas, Aydell e Clements](https://journals.ametsoc.org/view/journals/mwre/149/5/MWR-D-20-0198.1.xml)

| Produto | Como o obter ou interpretar | Limitações da interpretação |
|---|---|---|
| **Topo do eco e série temporal** | Em várias elevações, procurar o eco mais alto associado à coluna que ultrapasse um limiar de Z declarado. Repetir para cada volume e representar a altura em função do tempo. Manter o limiar, a referência vertical e a área acompanhada. | O alcance, a largura do feixe e a falta de elevações limitam a precisão. Se o feixe mais alto ainda contém eco, a sua altura é um limite inferior. O radar deteta dispersores como as cinzas. O topo da nuvem pode estar noutro local. |
| **Refletividade diferencial e correlação** | ZDR compara as refletividades horizontal e vertical no mesmo volume. Interpretá-la em conjunto com Z e ρHV. Uma zona de dispersores heterogéneos ligada ao foco em vários varrimentos é compatível com cinzas ou detritos. | Misturas de precipitação e detritos, ruído e alvos biológicos podem dar sinais ambíguos. O valor de ρHV por si só não permite identificar fumo. |
| **Evolução entre dois volumes** | Para distinguir ascensão, deslocação e enfraquecimento, comparar Z à mesma altitude ou os topos com limiar fixo. Registar o intervalo entre volumes. | A diferença no tempo descreve uma evolução. ZDR compara duas polarizações no mesmo instante. Ao deslocar-se, um eco pode deixar um défice na posição anterior e manter a intensidade. |

Para examinar uma **convergência ou rotação**, comparar a velocidade Doppler em volumes vizinhos tendo em conta a direção do feixe. Verificar um par de velocidades radiais opostas noutras elevações e, se a geometria o permitir, a partir de um segundo radar.

**Produtos para incêndios a desenvolver.** Uma máscara da coluna poderia associar ecos contíguos de um volume a um evento Tabula Caloris e segui-los no volume seguinte. A associação usaria o foco, a direção do transporte e a coerência polarimétrica. Uma vista 3D com cortes verticais mostraria os núcleos sucessivos, as células de chuva vizinhas e as zonas sem cobertura. Para validar a máscara, confrontá-la com contornos independentes, imagens de satélite e fotografias orientadas. Incluir dias sem coluna detetável para medir falsas associações. Os trabalhos publicados já permitem testar este método. [Identificação automática de colunas com radar em banda S](https://www.sciencedirect.com/science/article/pii/S0169809526001778)

<a id="depuis-le-terrain"></a>

## Observações de campo, sondagens e descargas elétricas

| Instrumento ou fonte | Sinal de origem | Produto útil para o incêndio e suas limitações |
|---|---|---|
| Observação visual, fotografia e vídeo | Vista do foco, da margem da coluna ou do céu a partir de uma posição conhecida. | Sequência datada e orientada, com o setor do perímetro e referências da paisagem. Um segundo ângulo ajuda a distinguir uma nuvem de fundo de um desenvolvimento nebuloso na coluna. |
| Estação meteorológica | Séries de vento, temperatura, humidade e pressão no local do sensor. | Série de rajadas ou de mudanças de vento e défice de pressão de vapor (VPD) a partir de temperatura e humidade simultâneas. Documentar a exposição, a altura e o intervalo de cálculo. Uma rajada localizada pode passar entre estações. |
| Radiossonda | Pressão, temperatura, humidade e posições sucessivas do balão, a partir das quais se deduz o vento. | Perfil termodinâmico e do vento, altura das camadas secas ou húmidas e inibição convectiva (CIN) para uma parcela definida. Registar a hora real de lançamento e a deriva do balão. Uma sondagem ambiental descreve o ar disponível para o fogo. |
| Rede terrestre de descargas elétricas ou sensor LI em satélite | Sinais eletromagnéticos nas estações da rede ou impulsos luminosos observados a partir do espaço. | Localização e cronologia da atividade elétrica segundo a definição do produto. Comparar com o eco de radar e o topo da nuvem tendo em conta a cobertura e a paralaxe do satélite. Atribuir uma nova ignição exige confirmação no terreno. |

[Nuvens *flammagenitus*, OMM](https://cloudatlas.wmo.int/en/flammagenitus.html) · [Radiossondagens, NWS](https://www.weather.gov/upperair/factsheet) · [Instrumentos MTG, EUMETSAT](https://www.eumetsat.int/meteosat-third-generation) · [Corrente de densidade em Pedrógão Grande](bibliographie.md#r26)

<a id="modèles-et-simulations"></a>

Uma vez detetada a atividade, as observações permitem inicializar e verificar os cenários. A escolha da ferramenta depende do fenómeno, da dimensão do setor e do prazo para decidir. [Escolher uma ferramenta de previsão](prevision.md)
