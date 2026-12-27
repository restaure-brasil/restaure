<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE TS>
<TS version="2.1" language="en" sourcelanguage="pt_BR">
  <context>
    <name>Restaure</name>
    <message>
      <location filename="../algoritmos/app.py" line="117" />
      <source>Cache do PDF do INCRA estava corrompido; baixando de novo...</source>
      <translation>The cached INCRA PDF was corrupted; downloading it again...</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="120" />
      <source>Baixando tabela de módulos fiscais do INCRA ({}) ...</source>
      <translation>Downloading the INCRA fiscal module table ({}) ...</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="132" />
      <source>Não consegui baixar o PDF do INCRA automaticamente ({erro}). Baixe manualmente de {url} e salve em {caminho}, depois rode de novo. Ou escolha o arquivo no campo 'Tabela de módulos fiscais'.</source>
      <translation>Could not download the INCRA PDF automatically ({erro}). Download it manually from {url}, save it to {caminho} and run again. Or select the file in the 'Fiscal module table' field.</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="141" />
      <source>O download do PDF do INCRA terminou, mas o arquivo não é um PDF válido (pode ser uma página de erro/bloqueio do site). Baixe manualmente de {url} e salve em {caminho}, depois rode de novo. Ou escolha o arquivo no campo 'Tabela de módulos fiscais'.</source>
      <translation>The INCRA PDF download finished, but the file is not a valid PDF (it may be an error/blocking page from the website). Download it manually from {url}, save it to {caminho} and run again. Or select the file in the 'Fiscal module table' field.</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="148" />
      <source>Download concluído.</source>
      <translation>Download complete.</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="166" />
      <source>pdftotext não encontrado neste sistema; usando pypdf...</source>
      <translation>pdftotext not found on this system; using pypdf...</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="168" />
      <source>pdftotext falhou ao ler o PDF; usando pypdf...</source>
      <translation>pdftotext could not read the PDF; using pypdf...</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="182" />
      <source>Não consegui extrair texto do PDF do INCRA: falha ao carregar a biblioteca 'pypdf' incluída no plugin ({}). Escolha um CSV com os módulos fiscais no campo 'Tabela de módulos fiscais'.</source>
      <translation>Could not extract text from the INCRA PDF: failed to load the 'pypdf' library bundled with the plugin ({}). Select a CSV with the fiscal modules in the 'Fiscal module table' field.</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="210" />
      <source>[módulos fiscais] {} municípios extraídos ({} linhas ignoradas).</source>
      <translation>[fiscal modules] {} municipalities extracted ({} lines skipped).</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="247" />
      <source>Não reconheci as colunas do CSV de módulos fiscais. O cabeçalho precisa ter uma coluna com o nome do município (ex.: municipio) e outra com o módulo fiscal em hectares (ex.: modulo_fiscal_ha).</source>
      <translation>Could not recognize the columns of the fiscal module CSV. The header must have one column with the municipality name (e.g. municipio) and another with the fiscal module in hectares (e.g. modulo_fiscal_ha).</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="275" />
      <source>Não encontrei o arquivo da tabela de módulos fiscais: {}</source>
      <translation>Fiscal module table file not found: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="281" />
      <source>O arquivo da tabela de módulos fiscais não é um PDF nem um CSV válido.</source>
      <translation>The fiscal module table file is neither a valid PDF nor a valid CSV.</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="285" />
      <source>O arquivo da tabela de módulos fiscais não trouxe nenhum município.</source>
      <translation>The fiscal module table file contains no municipalities.</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="287" />
      <source>Tabela de módulos fiscais lida do arquivo escolhido: {} municípios.</source>
      <translation>Fiscal module table read from the selected file: {} municipalities.</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="316" />
      <source>Município '{}' não encontrado na tabela de módulos fiscais. Confira a grafia (igual à do INCRA). Se a tabela estiver desatualizada, apague o arquivo modulos_fiscais_incra_cache.csv da pasta restaure_cache ou escolha a tabela no campo 'Tabela de módulos fiscais'.</source>
      <translation>Municipality '{}' not found in the fiscal module table. Check the spelling (it must match INCRA's). If the table is outdated, delete the file modulos_fiscais_incra_cache.csv from the restaure_cache folder or select the table in the 'Fiscal module table' field.</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="446" />
      <source>Excede o teto do Art. 61-B ({})</source>
      <translation>Exceeds the Art. 61-B cap ({})</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="449" />
      <source>Dentro do teto do Art. 61-B ({})</source>
      <translation>Within the Art. 61-B cap ({})</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="452" />
      <source>Sem teto, de 4 a 10 MF ({})</source>
      <translation>No cap, 4 to 10 FM ({})</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="455" />
      <source>Não se aplica, acima de 10 MF ({})</source>
      <translation>Not applicable, over 10 FM ({})</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="458" />
      <source>Outros, sem classificação ({})</source>
      <translation>Other, unclassified ({})</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="467" />
      <source>Passivo até 5%</source>
      <translation>Liability up to 5%</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="468" />
      <source>Passivo de 5% a 15%</source>
      <translation>Liability 5% to 15%</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="469" />
      <source>Passivo de 15% a 30%</source>
      <translation>Liability 15% to 30%</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="470" />
      <source>Passivo de 30% a 50%</source>
      <translation>Liability 30% to 50%</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="471" />
      <source>Passivo acima de 50%</source>
      <translation>Liability over 50%</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="499" />
      <source>Não consegui aplicar o estilo/contagem na camada: {}</source>
      <translation>Could not apply the style/count to the layer: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="508" />
      <source>Gerador de APP</source>
      <translation>APP Generator</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="511" />
      <location filename="../algoritmos/nascentes.py" line="53" />
      <source>2. Regularização Ambiental</source>
      <translation>2. Environmental Compliance</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="522" />
      <source>Gera área de preservação permanente APP automaticamente, considerando a escadinha com base na lei 12.651/12.</source>
      <translation>Automatically generates the APP (Permanent Preservation Area), taking into account the “escadinha” (stepped rule, Art. 61-A) based on Law No. 12,651/2012.</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="524" />
      <location filename="../algoritmos/geoportal_sigef/__init__.py" line="110" />
      <location filename="../algoritmos/memoriais/__init__.py" line="95" />
      <location filename="../algoritmos/nascentes.py" line="68" />
      <source>Elaborado por Dra. Ranieli dos Anjos de Souza e Dr. Valdir Moura</source>
      <translation>Developed by Dr. Ranieli dos Anjos de Souza and Dr. Valdir Moura</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="525" />
      <location filename="../algoritmos/geoportal_sigef/__init__.py" line="111" />
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1308" />
      <location filename="../algoritmos/memoriais/__init__.py" line="96" />
      <location filename="../algoritmos/nascentes.py" line="69" />
      <location filename="../algoritmos/ods_sigef.py" line="1875" />
      <source>Contato para treinamento: restaurear@gmail.com</source>
      <translation>Training contact: restaurear@gmail.com</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="526" />
      <location filename="../algoritmos/geoportal_sigef/__init__.py" line="112" />
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1309" />
      <location filename="../algoritmos/memoriais/__init__.py" line="97" />
      <location filename="../algoritmos/nascentes.py" line="70" />
      <location filename="../algoritmos/ods_sigef.py" line="1876" />
      <source>Fale conosco</source>
      <translation>Contact us</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="537" />
      <location filename="../algoritmos/nascentes.py" line="81" />
      <source>Hidrografia (linhas)</source>
      <translation>Hydrography (lines)</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="539" />
      <source>Campo com a largura do curso d'água (m)</source>
      <translation>Field with the watercourse width (m)</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="543" />
      <source>Rios / lagos / lagoas em polígono</source>
      <translation>Rivers / lakes / ponds (polygons)</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="546" />
      <source>Campo delimitador de hidrografia</source>
      <translation>Hydrography type field</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="550" />
      <source>Nascentes (pontos)</source>
      <translation>Springs (points)</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="553" />
      <source>Lotes / imóveis (polígonos)</source>
      <translation>Lots / properties (polygons)</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="555" />
      <source>Campo com o nome do município</source>
      <translation>Field with the municipality name</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="558" />
      <source>Tabela de módulos fiscais (PDF do INCRA ou CSV)</source>
      <translation>Fiscal module table (INCRA PDF or CSV)</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="560" />
      <source>Tabela de módulos fiscais</source>
      <translation>Fiscal module table</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="562" />
      <source>Raster de classes</source>
      <translation>Classified raster</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="564" />
      <source>Eliminar ilhas menores que (ha) [0 = não filtra]</source>
      <translation>Remove islands smaller than (ha) [0 = no filtering]</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="567" />
      <source>Suavizar bordas da zona consolidada (iterações) [0 = não suaviza]</source>
      <translation>Smooth consolidated zone edges (iterations) [0 = no smoothing]</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="571" />
      <source>Calcular áreas pelo vetor</source>
      <translation>Calculate areas from vectors</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="575" />
      <source>Código da classe: formação florestal</source>
      <translation>Class code: forest formation</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="576" />
      <source>Código da classe: área consolidada</source>
      <translation>Class code: consolidated area</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="577" />
      <source>Código da classe: corpo hídrico</source>
      <translation>Class code: water body</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="578" />
      <source>Código da classe: passivo</source>
      <translation>Class code: liability</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="579" />
      <source>Código da classe: floresta em regeneração</source>
      <translation>Class code: regenerating forest</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="587" />
      <source>Raio de APP de nascente, largura cheia (m)</source>
      <translation>Spring APP radius, full width (m)</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="593" />
      <source>Raio de APP de nascente, escadinha (m)</source>
      <translation>Spring APP radius, “escadinha” (m)</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="599" />
      <source>APP por lote (classes dentro da APP e checagem do Art. 61-B)</source>
      <translation>APP per lot (classes within the APP and Art. 61-B check)</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="602" />
      <source>Classes do lote inteiro</source>
      <translation>Classes of the whole lot</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="605" />
      <source>APP cheia (Art. 4º, sem escadinha, só para visualização)</source>
      <translation>Full APP (Art. 4, without “escadinha”, display only)</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="636" />
      <source>Hidrografia inválida.</source>
      <translation>Invalid hydrography.</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="638" />
      <source>Camada de lotes inválida.</source>
      <translation>Invalid lot layer.</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="640" />
      <source>Raster de classes inválido.</source>
      <translation>Invalid classified raster.</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="671" />
      <source>Gerando APP cheia (Art. 4º) ao longo da hidrografia...</source>
      <translation>Generating full APP (Art. 4) along the hydrography...</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="785" />
      <source>Identificando zona consolidada (classes 2 e 5) no raster...</source>
      <translation>Identifying the consolidated zone (classes 2 and 5) in the raster...</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="843" />
      <source>Lote fid={fid} | município={municipio} | área={area:.2f} ha | MF={mf:.3f} | pequena propriedade={pequena}</source>
      <translation>Lot fid={fid} | municipality={municipio} | area={area:.2f} ha | FM={mf:.3f} | small property={pequena}</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="969" />
      <source>Lote fid={}: nenhuma APP dentro do lote.</source>
      <translation>Lot fid={}: no APP within the lot.</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="1003" />
      <source>Calculando área de cada classe por lote...</source>
      <translation>Calculating the area of each class per lot...</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="1005" />
      <source>Modo: área geométrica (raster vetorizado x polígonos).</source>
      <translation>Mode: geometric area (vectorized raster x polygons).</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="1014" />
      <source>Modo: contagem de pixels (histograma zonal).</source>
      <translation>Mode: pixel count (zonal histogram).</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="1051" />
      <source>Não consegui criar a camada de APP cheia: {}</source>
      <translation>Could not create the full APP layer: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="1071" />
      <source>Lotes processados: {}</source>
      <translation>Lots processed: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="1107" />
      <source>Área mínima de ilha menor que 1 pixel: nada a filtrar.</source>
      <translation>Minimum island area is smaller than 1 pixel: nothing to filter.</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="1132" />
      <source>Filtro de ilhas aplicado: manchas &lt; {} ha (&lt; {} pixels) absorvidas pela classe vizinha. A floresta foi preservada ({} pixels que a peneira apagaria foram devolvidos).</source>
      <translation>Island filter applied: patches &lt; {} ha (&lt; {} pixels) merged into the neighboring class. Forest was preserved ({} pixels the sieve would have removed were restored).</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="1139" />
      <source>Não consegui filtrar as ilhas ({}); seguindo com o raster original.</source>
      <translation>Could not filter the islands ({}); continuing with the original raster.</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="1152" />
      <source>Não consegui abrir o raster: {}</source>
      <translation>Could not open the raster: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="1186" />
      <source>Zona consolidada (classes {} e {}): {:.2f} ha</source>
      <translation>Consolidated zone (classes {} and {}): {:.2f} ha</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="1208" />
      <source>Suavização aplicada (zona com {:.1f}% da área original).</source>
      <translation>Smoothing applied (zone at {:.1f}% of the original area).</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="1211" />
      <source>A suavização mudou a área da zona consolidada em mais de 10% ({:.1f}% da original). Usando a zona SEM suavizar.</source>
      <translation>Smoothing changed the consolidated zone area by more than 10% ({:.1f}% of the original). Using the zone WITHOUT smoothing.</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="1234" />
      <source>Não consegui recortar o raster pela extensão dos lotes ({}); vetorizando o raster inteiro (pode demorar).</source>
      <translation>Could not clip the raster to the lots' extent ({}); vectorizing the whole raster (this may take a while).</translation>
    </message>
    <message>
      <location filename="../algoritmos/app.py" line="1399" />
      <source>Não consegui acessar a camada intermediária '{}'.</source>
      <translation>Could not access the intermediate layer '{}'.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/__init__.py" line="26" />
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="22" />
      <source>Geodatabase SIGEF - Importar dados do Geoportal</source>
      <translation>Geodatabase SIGEF - Import data from the Geoportal</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/__init__.py" line="45" />
      <source>Parcelas do SIGEF pelo Geoportal do INCRA, limites com confrontantes e planilhas ODS</source>
      <translation>SIGEF parcels from the INCRA Geoportal, boundaries with adjoining parcels and ODS spreadsheets</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/__init__.py" line="48" />
      <source>Georreferenciamento</source>
      <translation>Georeferencing</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/__init__.py" line="75" />
      <source>O importador do Geoportal SIGEF só abre com a interface do QGIS.</source>
      <translation>The SIGEF Geoportal importer only opens with the QGIS interface.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/__init__.py" line="87" />
      <location filename="../algoritmos/memoriais/__init__.py" line="113" />
      <location filename="../algoritmos/memoriais/__init__.py" line="149" />
      <location filename="../algoritmos/ods_sigef.py" line="1846" />
      <source>1. Georreferenciamento</source>
      <translation>1. Georeferencing</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/__init__.py" line="100" />
      <source>Busca parcelas certificadas do SIGEF no Geoportal do INCRA pelos códigos (cole links, textos ou planilhas: os códigos são encontrados sozinhos) ou por uma área de referência (camada de polígonos ou área visível do mapa), e gera as camadas de parcelas e de limites com os confrontantes.</source>
      <translation>Searches the INCRA Geoportal for SIGEF certified parcels by code (paste links, text or spreadsheets: the codes are found automatically) or by a reference area (polygon layer or visible map area), and creates the parcel layers and the boundary layers with the adjoining parcels.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/__init__.py" line="104" />
      <source>Cada consulta alimenta uma base salva no perfil do QGIS, usada quando o Geoportal estiver fora do ar. A base pode ser baixada para uma região ou para o Brasil inteiro.</source>
      <translation>Every query feeds a saved database in the QGIS profile, used when the Geoportal is offline. The database can be downloaded for a region or for the whole of Brazil.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/__init__.py" line="107" />
      <source>Também importa planilhas ODS do SIGEF (uma, várias ou ZIPs) em vértices, limites e parcelas. As camadas podem ser salvas em GeoPackage.</source>
      <translation>It also imports SIGEF ODS spreadsheets (one, several or ZIPs) into vertices, boundaries and parcels. The layers can be saved to a GeoPackage.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/__init__.py" line="109" />
      <location filename="../algoritmos/memoriais/__init__.py" line="94" />
      <source>Também em Complementos › Restaure › Georreferenciamento.</source>
      <translation>Also available in Plugins › Restaure › Georeferencing.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="70" />
      <source>Parcelas SIGEF – Geoportal do INCRA</source>
      <translation>SIGEF parcels – INCRA Geoportal</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="72" />
      <source>Área de Códigos SIGEF</source>
      <translation>SIGEF codes</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="76" />
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="201" />
      <source>{} código(s) encontrado(s)</source>
      <translation>{} code(s) found</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="80" />
      <source>Área de referência (quando não houver códigos)</source>
      <translation>Reference area (when there are no codes)</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="84" />
      <source>Área visível do mapa</source>
      <translation>Visible map area</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="88" />
      <source>Camada de polígonos que define ONDE buscar as parcelas (ex.: limite do município, da fazenda, de um assentamento).
Sem camada escolhida, vale a área que está visível na tela do mapa.</source>
      <translation>Polygon layer that defines WHERE to search for parcels (e.g. the boundary of a municipality, a farm or a settlement).
With no layer selected, the area currently visible on the map is used.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="95" />
      <source>Gerar:</source>
      <translation>Create:</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="96" />
      <source>Parcelas</source>
      <translation>Parcels</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="97" />
      <source>Limites com confrontantes</source>
      <translation>Boundaries with adjoining parcels</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="104" />
      <source>Tolerância para encontrar o confrontante:</source>
      <translation>Tolerance to find the adjoining parcel:</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="111" />
      <source>Distância máxima entre os limites de duas parcelas para considerá-las confrontantes. Aumente se aparecer 'Limite a definir' entre parcelas vizinhas; diminua se pegar parcelas do outro lado de estradas.</source>
      <translation>Maximum distance between the boundaries of two parcels for them to be considered adjoining. Increase it if 'Limite a definir' (boundary to be defined) appears between neighbouring parcels; decrease it if parcels on the other side of roads are picked up.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="118" />
      <source>Aproximar às parcelas encontradas (busca por código)</source>
      <translation>Zoom to the parcels found (search by code)</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="122" />
      <source>Importar do Geoportal</source>
      <translation>Import from the Geoportal</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="128" />
      <source>Base salva (usada quando o Geoportal estiver fora do ar)</source>
      <translation>Saved database (used when the Geoportal is offline)</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="135" />
      <source>Baixar só a região</source>
      <translation>Download the region only</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="136" />
      <source>Baixa para a base salva todas as parcelas da região.

Região = a camada escolhida em "Área de referência" (acima) ou, se não houver camada escolhida, a área visível do mapa.</source>
      <translation>Downloads all parcels of the region to the saved database.

Region = the layer selected in "Reference area" (above) or, if no layer is selected, the visible map area.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="140" />
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="304" />
      <source>Baixar o Brasil inteiro</source>
      <translation>Download the whole of Brazil</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="141" />
      <source>Baixa todas as parcelas do SIGEF. Demora e ocupa vários GB; pode ser interrompido e retomado.</source>
      <translation>Downloads all SIGEF parcels. It takes a long time and uses several GB; it can be interrupted and resumed.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="150" />
      <source>Planilhas ODS do SIGEF</source>
      <translation>SIGEF ODS spreadsheets</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="152" />
      <source>Planilhas .ods ou ZIP com várias planilhas:</source>
      <translation>.ods spreadsheets or a ZIP with several spreadsheets:</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="155" />
      <source>Planilhas SIGEF</source>
      <translation>SIGEF spreadsheets</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="156" />
      <source>Selecione planilhas ODS do SIGEF ou ZIPs com planilhas</source>
      <translation>Select SIGEF ODS spreadsheets or ZIPs with spreadsheets</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="158" />
      <source>Importar planilhas ODS</source>
      <translation>Import ODS spreadsheets</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="164" />
      <source>Salvar em GeoPackage na pasta:</source>
      <translation>Save to GeoPackage in the folder:</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="172" />
      <source>Cancelar</source>
      <translation>Cancel</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="180" />
      <source>Para treinamentos fale conosco</source>
      <translation>Contact us for training</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="225" />
      <source>Cancelando…</source>
      <translation>Cancelling…</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="235" />
      <source>área visível do mapa</source>
      <translation>visible map area</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="244" />
      <source>a camada de referência não tem feições</source>
      <translation>the reference layer has no features</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="246" />
      <source>camada '{}'</source>
      <translation>layer '{}'</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="254" />
      <source>Salvo em: {}</source>
      <translation>Saved to: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="277" />
      <source>Base salva desatualizada</source>
      <translation>Saved database out of date</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="278" />
      <source>O Brasil inteiro foi baixado para a base salva em {} (há {} dias).

Atualizar agora? Pode demorar, e você pode cancelar e continuar depois.
Se escolher Não, aviso de novo em {} dias.</source>
      <translation>The whole of Brazil was downloaded to the saved database on {} ({} days ago).

Update now? It may take a while, and you can cancel and continue later.
If you choose No, you will be reminded again in {} days.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="290" />
      <source>Base salva vazia. Ela é preenchida a cada consulta ao Geoportal ou pelos botões abaixo.</source>
      <translation>The saved database is empty. It is filled with every Geoportal query or with the buttons below.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="293" />
      <source>Base salva: {} parcelas</source>
      <translation>Saved database: {} parcels</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="295" />
      <source> (última atualização em {})</source>
      <translation> (last updated on {})</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="301" />
      <source>o Brasil inteiro</source>
      <translation>the whole of Brazil</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="305" />
      <source>Isso baixa todas as parcelas do SIGEF (milhões) para a base salva. Pode levar horas e ocupar vários GB no disco.

Você pode cancelar e repetir depois: o que já foi baixado nas últimas 24 h não é baixado de novo.

Continuar?</source>
      <translation>This downloads all SIGEF parcels (millions) to the saved database. It may take hours and use several GB of disk space.

You can cancel and repeat it later: whatever was downloaded in the last 24 h is not downloaded again.

Continue?</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="319" />
      <source>Região grande</source>
      <translation>Large region</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="320" />
      <source>A região ({}) tem cerca de {:.0f} × {:.0f} km. Baixar tudo isso pode demorar bastante.

Dica: escolha em "Área de referência" uma camada menor (ex.: o município) ou aproxime o mapa.

Continuar?</source>
      <translation>The region ({}) is about {:.0f} × {:.0f} km. Downloading all of it may take quite a while.

Tip: choose a smaller layer in "Reference area" (e.g. the municipality) or zoom in on the map.

Continue?</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="330" />
      <source>&lt;b&gt;Baixando {} para a base salva…&lt;/b&gt;</source>
      <translation>&lt;b&gt;Downloading {} to the saved database…&lt;/b&gt;</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="345" />
      <source>Interrompido</source>
      <translation>Interrupted</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="345" />
      <source>Concluído</source>
      <translation>Done</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="346" />
      <source>&lt;b&gt;{}.&lt;/b&gt; {} quadrantes baixados, {} pulados (já baixados há menos de 24 h), {} falharam{}.</source>
      <translation>&lt;b&gt;{}.&lt;/b&gt; {} tiles downloaded, {} skipped (already downloaded less than 24 h ago), {} failed{}.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="349" />
      <source>, {} na fila</source>
      <translation>, {} queued</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="358" />
      <source>Marque Parcelas e/ou Limites.</source>
      <translation>Check Parcels and/or Boundaries.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="370" />
      <source>&lt;b&gt;Buscando {} parcela(s) no Geoportal…&lt;/b&gt;</source>
      <translation>&lt;b&gt;Searching the Geoportal for {} parcel(s)…&lt;/b&gt;</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="375" />
      <source>Buscando as parcelas vizinhas para os confrontantes…</source>
      <translation>Searching for the neighbouring parcels to find the adjoining parcels…</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="379" />
      <source>&lt;b&gt;Importando as parcelas da {}…&lt;/b&gt;</source>
      <translation>&lt;b&gt;Importing the parcels of the {}…&lt;/b&gt;</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="397" />
      <source>Encontradas &lt;b&gt;{} de {}&lt;/b&gt; parcelas.</source>
      <translation>Found &lt;b&gt;{} of {}&lt;/b&gt; parcels.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="399" />
      <source>Não encontradas ({}):&lt;br&gt;{}</source>
      <translation>Not found ({}):&lt;br&gt;{}</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="402" />
      <source>Essas parcelas não estão na base salva (nunca foram consultadas com o Geoportal no ar).</source>
      <translation>These parcels are not in the saved database (they were never queried while the Geoportal was online).</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="405" />
      <source>Podem ser parcelas canceladas, substituídas ou ainda não publicadas no Geoportal.</source>
      <translation>They may be parcels that were cancelled, replaced or not yet published on the Geoportal.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="408" />
      <source>Encontradas &lt;b&gt;{}&lt;/b&gt; parcelas na área.</source>
      <translation>Found &lt;b&gt;{}&lt;/b&gt; parcels in the area.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="417" />
      <source>{} trecho(s) de limite sem parcela vizinha cadastrada: 'Limite a definir'.</source>
      <translation>{} boundary segment(s) without a registered neighbouring parcel: 'Limite a definir' (boundary to be defined).</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="420" />
      <source>SIGEF – Geoportal ({} parcelas) {}{}</source>
      <translation>SIGEF – Geoportal ({} parcels) {}{}</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="422" />
      <source> - base salva</source>
      <translation> - saved database</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="436" />
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="460" />
      <source>&lt;b&gt;Concluído.&lt;/b&gt;</source>
      <translation>&lt;b&gt;Done.&lt;/b&gt;</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="442" />
      <source>Escolha as planilhas ODS ou o ZIP com as planilhas.</source>
      <translation>Choose the ODS spreadsheets or the ZIP with the spreadsheets.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="446" />
      <source>&lt;b&gt;Lendo planilhas ODS…&lt;/b&gt;</source>
      <translation>&lt;b&gt;Reading ODS spreadsheets…&lt;/b&gt;</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/dialogo.py" line="456" />
      <source>Planilhas ODS ({} parcelas) {}</source>
      <translation>ODS spreadsheets ({} parcels) {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/estilo.py" line="69" />
      <source>Marco (M)</source>
      <translation>Monument (M)</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/estilo.py" line="70" />
      <source>Ponto (P)</source>
      <translation>Point (P)</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/estilo.py" line="71" />
      <source>Virtual (V)</source>
      <translation>Virtual (V)</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/estilo.py" line="95" />
      <source>Conflito de coordenadas</source>
      <translation>Coordinate conflict</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/estilo.py" line="106" />
      <source>Outros</source>
      <translation>Others</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/estilo.py" line="139" />
      <source>Sem tipo</source>
      <translation>No type</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/estilo.py" line="155" />
      <source>Com confrontante</source>
      <translation>With adjoining parcel</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/estilo.py" line="156" />
      <source>Limite a definir</source>
      <translation>Boundary to be defined</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/estilo.py" line="172" />
      <source>posse com geo aprovado</source>
      <translation>possession with approved georeferencing</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/estilo.py" line="173" />
      <source>área com geo registrado na matrícula</source>
      <translation>area with georeferencing registered in the property record</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/estilo.py" line="174" />
      <source>área titulada com geo aprovado</source>
      <translation>titled area with approved georeferencing</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/estilo.py" line="175" />
      <source>em fiscalização</source>
      <translation>under inspection</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/estilo.py" line="247" />
      <source>Sem status</source>
      <translation>No status</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="87" />
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="90" />
      <source>falha de conexão com o Geoportal</source>
      <translation>connection to the Geoportal failed</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="98" />
      <source>o Geoportal recusou a consulta ({}): {}</source>
      <translation>the Geoportal rejected the query ({}): {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="102" />
      <source>página HTML</source>
      <translation>HTML page</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="103" />
      <source>o Geoportal devolveu uma página em vez de dados ({}): {}</source>
      <translation>the Geoportal returned a page instead of data ({}): {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="110" />
      <source>lista de camadas</source>
      <translation>layer list</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="114" />
      <source>resposta ilegível ao listar as camadas</source>
      <translation>unreadable response when listing the layers</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="158" />
      <source>Geoportal do INCRA: camada '{}' ({}).</source>
      <translation>INCRA Geoportal: layer '{}' ({}).</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="163" />
      <source>camada de parcelas do SIGEF não encontrada em {}</source>
      <translation>SIGEF parcel layer not found at {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="164" />
      <source>não consegui conectar ao Geoportal do INCRA. {}</source>
      <translation>could not connect to the INCRA Geoportal. {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="193" />
      <source>não consegui ler a resposta do Geoportal ({})</source>
      <translation>could not read the Geoportal response ({})</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="236" />
      <source>estrutura da camada</source>
      <translation>layer structure</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="239" />
      <source>não encontrei o campo do código da parcela na camada</source>
      <translation>the parcel code field was not found in the layer</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="249" />
      <source>teste do campo</source>
      <translation>field test</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="263" />
      <source>busca por código</source>
      <translation>search by code</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="267" />
      <source>{} de {} códigos consultados…</source>
      <translation>{} of {} codes queried…</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="283" />
      <source>busca por área</source>
      <translation>search by area</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="287" />
      <source>A área tem {} parcelas ou mais; só as primeiras vieram. Reduza a área.</source>
      <translation>The area has {} parcels or more; only the first ones were returned. Reduce the area.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="306" />
      <source>base salva</source>
      <translation>saved database</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="316" />
      <source>⚠ Geoportal indisponível ({}). Usei a &lt;b&gt;base salva de {}&lt;/b&gt;.{}</source>
      <translation>⚠ Geoportal unavailable ({}). Used the &lt;b&gt;saved database from {}&lt;/b&gt;.{}</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="332" />
      <source>{} Essas parcelas também não estão na base salva.</source>
      <translation>{} These parcels are not in the saved database either.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="343" />
      <source>Ela só tem parcelas já consultadas antes, então pode faltar alguma da área.</source>
      <translation>It only contains parcels queried before, so some parcels of the area may be missing.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="361" />
      <source>{} Também não há parcelas dessa área na base salva.</source>
      <translation>{} There are no parcels for this area in the saved database either.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="421" />
      <source>carga da base salva</source>
      <translation>saved database download</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="425" />
      <source>resposta ilegível do Geoportal (carga da base salva)</source>
      <translation>unreadable Geoportal response (saved database download)</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="466" />
      <source>quadrante {} falhou: {}</source>
      <translation>tile {} failed: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="468" />
      <source>o Geoportal parou de responder; repita depois para continuar de onde parou.</source>
      <translation>the Geoportal stopped responding; repeat later to continue where it stopped.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="476" />
      <source>quadrante {} tem {}+ parcelas e não dá para dividir mais; pode faltar alguma.</source>
      <translation>tile {} has {}+ parcels and cannot be split any further; some parcels may be missing.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geoportal.py" line="481" />
      <source>{} quadrantes baixados, {} na fila · {} parcelas recebidas</source>
      <translation>{} tiles downloaded, {} queued · {} parcels received</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geracao.py" line="13" />
      <source>Vértices</source>
      <translation>Vertices</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geracao.py" line="13" />
      <source>Limites (Geoportal)</source>
      <translation>Boundaries (Geoportal)</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geracao.py" line="14" />
      <source>Parcelas (Geoportal)</source>
      <translation>Parcels (Geoportal)</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geracao.py" line="245" />
      <source>Não salvei '{}' no GeoPackage ({}); ficou como camada temporária.</source>
      <translation>Could not save '{}' to the GeoPackage ({}); it was kept as a temporary layer.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/geracao.py" line="322" />
      <source>Abrir no SIGEF</source>
      <translation>Open in SIGEF</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/ods.py" line="101" />
      <source>meridiano central não encontrado</source>
      <translation>central meridian not found</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/ods.py" line="176" />
      <source>⚠ {} ({}): vértice {} ignorado, coordenada ilegível</source>
      <translation>⚠ {} ({}): vertex {} skipped, unreadable coordinate</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/ods.py" line="187" />
      <source>⚠ {} ({}): sigmas e altitude não encontrados. Primeira linha lida: {}</source>
      <translation>⚠ {} ({}): sigmas and altitude not found. First row read: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/ods.py" line="198" />
      <source>não é uma planilha ODS válida</source>
      <translation>not a valid ODS spreadsheet</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/ods.py" line="202" />
      <source>planilha com senha de abertura</source>
      <translation>spreadsheet protected by an opening password</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/ods.py" line="208" />
      <source>conteúdo ilegível</source>
      <translation>unreadable content</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/ods.py" line="220" />
      <source>nenhum perímetro com vértices (fora do modelo SIGEF?)</source>
      <translation>no perimeter with vertices (not in the SIGEF template?)</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/ods.py" line="248" />
      <source>{}: {} planilha(s)</source>
      <translation>{}: {} spreadsheet(s)</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/ods.py" line="263" />
      <source>{} de {} planilhas lidas…</source>
      <translation>{} of {} spreadsheets read…</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/ods.py" line="264" />
      <source>Lidas {} planilha(s): {} perímetro(s), {} com erro.</source>
      <translation>Read {} spreadsheet(s): {} perimeter(s), {} with errors.</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/ods.py" line="286" />
      <source>Vértices ODS</source>
      <translation>ODS vertices</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/ods.py" line="291" />
      <source>Limites ODS</source>
      <translation>ODS boundaries</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/ods.py" line="295" />
      <source>Parcelas ODS</source>
      <translation>ODS parcels</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/ods.py" line="368" />
      <source>⚠ Vértice {} com coordenadas diferentes em: {}</source>
      <translation>⚠ Vertex {} with different coordinates in: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/geoportal_sigef/ods.py" line="383" />
      <source>{} vértice(s) com coordenadas diferentes entre planilhas (campo conflito = sim).</source>
      <translation>{} vertex/vertices with different coordinates across spreadsheets (field conflito = sim).</translation>
    </message>
    <message>
      <location filename="../algoritmos/lancador.py" line="53" />
      <source>Esta ferramenta só abre com a interface do QGIS.</source>
      <translation>This tool only opens from the QGIS interface.</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="47" />
      <source>Painel de medidas ao vivo</source>
      <translation>Live measurements panel</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="162" />
      <source>Medidas ao vivo: preencher coluna {}</source>
      <translation>Live measurements: fill column {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="184" />
      <source>Medidas ao vivo: Z dos pontos pela coluna</source>
      <translation>Live measurements: point Z from column</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="257" />
      <source>Medidas ao vivo: Z pelos pontos</source>
      <translation>Live measurements: Z from points</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="301" />
      <source>Vértices sem ponto (Medidas ao vivo)</source>
      <translation>Vertices without point (Live measurements)</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="471" />
      <source>pontos 2D, sem coluna z</source>
      <translation>2D points, no z column</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="475" />
      <source>%s com coluna z ≠ Z (vale a coluna)</source>
      <translation>%s with z column ≠ Z (column prevails)</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="477" />
      <source>%s com z só na coluna</source>
      <translation>%s with z only in the column</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="479" />
      <source>%s com z só na geometria</source>
      <translation>%s with z only in the geometry</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="481" />
      <source>%s sem z nenhum</source>
      <translation>%s with no z at all</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="485" />
      <source>{} (de {} pontos)</source>
      <translation>{} (of {} points)</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="488" />
      <source>camada 2D: não guarda z</source>
      <translation>2D layer: does not store z</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="505" />
      <source>%s%s de %s%s vértices sem z</source>
      <translation>%s%s of %s%s vertices without z</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="531" />
      <source>Camadas sem z – %s</source>
      <translation>Layers without z – %s</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="534" />
      <source>Estas camadas têm vértices sem altitude (z vazio ou 0). O cálculo continua; nesses vértices a precisão do SGL diminui.
Marque as que quer preencher ou clique em Ignorar. Este aviso só volta quando o painel for fechado e aberto de novo.</source>
      <translation>These layers have vertices without altitude (z empty or 0). The calculation continues, but SGL accuracy is reduced at those vertices.
Check the ones you want to fill or click Ignore. This warning only appears again after the panel is closed and reopened.</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="548" />
      <source>Não dá para preencher aqui: converta a camada para 3D ou gere o z a partir de um MDE.</source>
      <translation>Cannot be filled here: convert the layer to 3D or derive z from a DEM.</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="554" />
      <source>Polígonos e linhas recebem o z dos pontos de:</source>
      <translation>Polygons and lines get z from the points of:</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="565" />
      <source>Pontos: a coluna z e o Z da geometria ficam iguais (vale a coluna; o que estiver vazio é preenchido pelo outro).</source>
      <translation>Points: the z column and the geometry Z are made equal (the column prevails; whichever is empty is filled from the other).</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="572" />
      <source>Preencher marcadas</source>
      <translation>Fill checked</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="573" />
      <source>Ignorar</source>
      <translation>Ignore</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="591" />
      <source>Nenhuma camada marcada.</source>
      <translation>No layer checked.</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="603" />
      <source>%s: %d coluna(s) preenchida(s) pelo Z, %d ponto(s) com o Z da coluna.</source>
      <translation>%s: %d column value(s) filled from Z, %d point(s) set to the column Z.</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="607" />
      <source>Escolha a camada de pontos para preencher polígonos e linhas.</source>
      <translation>Choose the point layer to fill polygons and lines.</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="611" />
      <source>%s: %s vértice(s) receberam z de '%s'; %s sem ponto correspondente.</source>
      <translation>%s: %s vertex(es) received z from '%s'; %s without a matching point.</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="617" />
      <source>Vértices sem ponto: camada '%s'.</source>
      <translation>Vertices without point: layer '%s'.</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="620" />
      <source>As camadas ficaram em edição: confira e salve.</source>
      <translation>The layers were left in edit mode: review and save.</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="623" />
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1151" />
      <location filename="../algoritmos/memoriais/dialogo.py" line="246" />
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="88" />
      <source>Fechar</source>
      <translation>Close</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="834" />
      <source>%s (elipsoidal)</source>
      <translation>%s (ellipsoidal)</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="873" />
      <source>camada sem SRC definido</source>
      <translation>layer has no CRS defined</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="894" />
      <source>camada grande: selecione as feições</source>
      <translation>large layer: select the features</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="968" />
      <source>Arraste para mover • clique direito: escolher o SRC, copiar, fechar</source>
      <translation>Drag to move • right-click: choose CRS, copy, close</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1048" />
      <source>Ative uma camada de polígonos ou linhas</source>
      <translation>Activate a polygon or line layer</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1053" />
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1210" />
      <source>%d selecionada(s)</source>
      <translation>%d selected</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1055" />
      <source>%d editada(s)</source>
      <translation>%d edited</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1057" />
      <source>total (%d)</source>
      <translation>total (%d)</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1058" />
      <source>editando</source>
      <translation>editing</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1061" />
      <source>camada: {}</source>
      <translation>layer: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1077" />
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1081" />
      <source>diferença</source>
      <translation>difference</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1081" />
      <source>SRC</source>
      <translation>CRS</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1122" />
      <source>SIRGAS 2000 / UTM – fuso automático</source>
      <translation>SIRGAS 2000 / UTM – automatic zone</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1123" />
      <source>SRC da camada</source>
      <translation>Layer CRS</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1128" />
      <source>Escolher outro SRC…</source>
      <translation>Choose another CRS…</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1129" />
      <source>Outro SRC: %s…</source>
      <translation>Other CRS: %s…</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1134" />
      <source>Altitude (z) para o SGL</source>
      <translation>Altitude (z) for SGL</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1135" />
      <source>Ordem: Z da geometria → camada de vértices → média da feição → altitude fixa → 0</source>
      <translation>Order: geometry Z → vertex layer → feature average → fixed altitude → 0</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1139" />
      <source>Buscar z na camada de vértices: %s</source>
      <translation>Get z from vertex layer: %s</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1140" />
      <source>Buscar z na camada de vértices…</source>
      <translation>Get z from vertex layer…</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1145" />
      <source>Altitude fixa…</source>
      <translation>Fixed altitude…</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1145" />
      <source>Altitude fixa: %s m</source>
      <translation>Fixed altitude: %s m</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1150" />
      <source>Copiar valores</source>
      <translation>Copy values</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1161" />
      <source>Camada de vértices (pontos) com o z – campo &lt;b&gt;z&lt;/b&gt; ou Z da geometria (vale o campo).&lt;br&gt;Cada vértice do polígono usa o z do ponto coincidente (até %s cm).</source>
      <translation>Vertex (point) layer with z – &lt;b&gt;z&lt;/b&gt; field or geometry Z (the field prevails).&lt;br&gt;Each polygon vertex uses the z of the coincident point (within %s cm).</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1188" />
      <source>Altitude usada quando NENHUM vértice da feição tem z (m).
Se alguns tiverem, os que faltam usam a média deles:</source>
      <translation>Altitude used when NO vertex of the feature has z (m).
If some do, the missing ones use their average:</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1210" />
      <source>camada inteira (%d)</source>
      <translation>whole layer (%d)</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1216" />
      <source>Valores copiados.</source>
      <translation>Values copied.</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1241" />
      <source>Área (ha) e perímetro (km) em tempo real – SRC escolhido x SGL</source>
      <translation>Area (ha) and perimeter (km) in real time – chosen CRS vs SGL</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1244" />
      <source>Ferramentas úteis</source>
      <translation>Utilities</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1284" />
      <source>3. Ferramentas úteis</source>
      <translation>3. Utilities</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1297" />
      <source>Caixinha flutuante sobre o mapa com área (ha) e perímetro (km) em tempo real: SRC escolhido x SGL (como o SIGEF) e a diferença. Escolhe sozinha o que medir: com uma camada em edição, as feições criadas ou alteradas nessa edição; sem edição, o total da camada ativa; com seleção, a seleção.</source>
      <translation>Floating box over the map showing area (ha) and perimeter (km) in real time: chosen CRS vs SGL (Local Geodetic System, as used by SIGEF) and the difference. It decides on its own what to measure: with a layer in edit mode, the features created or modified in that editing session; without editing, the whole active layer; with a selection, the selection.</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1301" />
      <source>Altitude de cada vértice para o SGL: Z da geometria → camada de vértices (vale a coluna z; ponto coincidente até 1 cm) → média da feição → altitude fixa → 0. Um aviso único por sessão lista as camadas sem z, com opção de preencher ou ignorar. Nada é salvo automaticamente.</source>
      <translation>Altitude of each vertex for SGL: geometry Z → vertex layer (the z column prevails; coincident point within 1 cm) → feature average → fixed altitude → 0. A single warning per session lists the layers without z, with the option to fill or ignore. Nothing is saved automatically.</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1305" />
      <source>Arraste para mover; clique direito para escolher o SRC, a camada de vértices, copiar ou fechar. Também em Complementos › Restaure › Ferramentas úteis.</source>
      <translation>Drag to move; right-click to choose the CRS or the vertex layer, copy or close. Also available under Plugins › Restaure › Utilities.</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1307" />
      <source>Elaborado por Dra. Ranieli dos Anjos de Souza</source>
      <translation>Developed by Dr. Ranieli dos Anjos de Souza</translation>
    </message>
    <message>
      <location filename="../algoritmos/medidas_ao_vivo.py" line="1312" />
      <source>O painel de medidas ao vivo só abre com a interface do QGIS.</source>
      <translation>The live measurements panel only opens with the QGIS interface.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/__init__.py" line="26" />
      <source>Memorial e Planta (Word e PDF)</source>
      <translation>Memorial and Plan (Word and PDF)</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/__init__.py" line="27" />
      <source>Memorial SIGEF - PDF para texto corrido</source>
      <translation>SIGEF Memorial - PDF to running text</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/__init__.py" line="47" />
      <source>Memorial descritivo e planta padrão INCRA/SIGEF a partir das camadas</source>
      <translation>INCRA/SIGEF standard descriptive memorial and plan from the layers</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/__init__.py" line="50" />
      <source>Lê o PDF do memorial do SIGEF e gera o memorial em texto corrido</source>
      <translation>Reads the SIGEF memorial PDF and generates the memorial as running text</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/__init__.py" line="101" />
      <source>O Memorial e Planta só abre com a interface do QGIS.</source>
      <translation>Memorial and Plan only opens from the QGIS interface.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/__init__.py" line="123" />
      <source>Gera, para cada lote (selecionados ou todos), um Word com o memorial descritivo em texto corrido no modelo do SIGEF, a tabela de coordenadas, azimutes e distâncias e a planta no layout da planta do SIGEF, além da planta em PDF (A4 a A0).</source>
      <translation>For each lot (selected or all), generates a Word file with the descriptive memorial as running text following the SIGEF template, the coordinate table with azimuths and distances, and the plan in the SIGEF plan layout, plus the plan as a PDF (A4 to A0).</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/__init__.py" line="126" />
      <source>Funciona com qualquer banco: camadas de parcela (polígono), vértices (ponto) e limites (linha, opcional). Os vértices são casados pelo código, os confrontantes vêm dos limites ou do lote vizinho, e os dados do imóvel são lidos da camada (o que faltar pode ser digitado ou sai em branco). Imóveis com várias partes são descritos parte a parte. Cálculo no padrão SIGEF (geodésico, SGL) ou UTM. Logo opcional.</source>
      <translation>Works with any database: parcel (polygon), vertex (point) and boundary (line, optional) layers. Vertices are matched by code, adjoining owners come from the boundaries or from the neighboring lot, and property data is read from the layer (anything missing can be typed in or is left blank). Properties with several parts are described part by part. Calculation following the SIGEF standard (geodesic, SGL) or UTM. Optional logo.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/__init__.py" line="137" />
      <source>O Memorial SIGEF só abre com a interface do QGIS.</source>
      <translation>SIGEF Memorial only opens from the QGIS interface.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/__init__.py" line="159" />
      <source>Lê um ou vários PDFs do memorial descritivo gerado pelo SIGEF (ou um ZIP com vários) e gera, para cada um, um Word A4 com o memorial em texto corrido: quadro com os dados do imóvel, descrição do perímetro com azimutes, distâncias e confrontações, fecho e assinatura do responsável técnico. Os valores são os do PDF, sem recálculo. Logo opcional.</source>
      <translation>Reads one or more descriptive memorial PDFs generated by SIGEF (or a ZIP with several) and generates, for each one, an A4 Word file with the memorial as running text: a table with the property data, the perimeter description with azimuths, distances and adjoining owners, closing statement and the technical manager's signature. Values are taken from the PDF, without recalculation. Optional logo.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/core/leitor_sigef.py" line="176" />
      <source>não encontrei a tabela de vértices (o PDF é um memorial do SIGEF?)</source>
      <translation>vertex table not found (is the PDF a SIGEF memorial?)</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/core/leitor_sigef.py" line="193" />
      <source>linha {}: o segmento vai para {}, mas a linha seguinte é {} (confira a leitura).</source>
      <translation>row {}: the segment goes to {}, but the next row is {} (check the reading).</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/core/leitor_sigef.py" line="196" />
      <source>nenhuma confrontação lida.</source>
      <translation>no adjoining owners were read.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/core/planta.py" line="786" />
      <location filename="../algoritmos/memoriais/core/planta.py" line="807" />
      <source>não consegui abrir o arquivo para escrita (está aberto em outro programa?)</source>
      <translation>could not open the file for writing (is it open in another program?)</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/core/planta.py" line="792" />
      <location filename="../algoritmos/memoriais/core/planta.py" line="814" />
      <source>{} não gravou o arquivo</source>
      <translation>{} did not write the file</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="61" />
      <source>Denominação</source>
      <translation>Name</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="62" />
      <source>Proprietário(a)</source>
      <translation>Owner</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="63" />
      <source>CPF/CNPJ</source>
      <translation>CPF/CNPJ (tax ID)</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="64" />
      <source>Matrícula do imóvel</source>
      <translation>Property registration number (matrícula)</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="65" />
      <source>Cartório de Registro de Imóveis (CNS)</source>
      <translation>Real Estate Registry notary office (CNS)</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="66" />
      <source>Código INCRA/SNCR</source>
      <translation>INCRA/SNCR code</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="67" />
      <source>Município/UF</source>
      <translation>Municipality/State</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="68" />
      <source>Natureza da área</source>
      <translation>Nature of the area</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="69" />
      <source>Data</source>
      <translation>Date</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="70" />
      <source>Responsável técnico(a)</source>
      <translation>Technical manager</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="71" />
      <source>Formação</source>
      <translation>Degree</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="72" />
      <source>Conselho profissional</source>
      <translation>Professional council</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="73" />
      <source>Cód. credenciado(a) INCRA</source>
      <translation>INCRA accreditation code</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="74" />
      <source>Documento de RT (ART/TRT)</source>
      <translation>Technical responsibility document (ART/TRT)</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="82" />
      <source>Restaure – Memorial e Planta  (Restaure {})</source>
      <translation>Restaure – Memorial and Plan  (Restaure {})</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="92" />
      <source>Camadas</source>
      <translation>Layers</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="94" />
      <source>Carregar camadas de um arquivo (opcional)…</source>
      <translation>Load layers from a file (optional)…</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="95" />
      <source>Para quando as camadas ainda não estão no projeto: escolha um GeoPackage (ex.: o banco do SIGEF/GeoRural) ou Shapefile e o plugin adiciona todas as camadas dele ao projeto e já seleciona parcela, vértice e limite abaixo.</source>
      <translation>For when the layers are not in the project yet: choose a GeoPackage (e.g. the SIGEF/GeoRural database) or Shapefile and the plugin adds all its layers to the project and selects the parcel, vertex and boundary layers below.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="110" />
      <source>Parcela / lote (polígono):</source>
      <translation>Parcel / lot (polygon):</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="111" />
      <source>   Coluna do lote*:</source>
      <translation>   Lot column*:</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="116" />
      <source>Vértices / pontos:</source>
      <translation>Vertices / points:</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="117" />
      <source>   Código do vértice*:</source>
      <translation>   Vertex code*:</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="118" />
      <source>   Altitude (vazio = Z da geometria):</source>
      <translation>   Altitude (empty = geometry Z):</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="124" />
      <source>Limites (linha):</source>
      <translation>Boundaries (line):</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="125" />
      <source>   Confrontante*:</source>
      <translation>   Adjoining owner*:</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="133" />
      <source>O que gerar</source>
      <translation>What to generate</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="136" />
      <source>Lotes selecionados</source>
      <translation>Selected lots</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="137" />
      <source>Todos os lotes da camada</source>
      <translation>All lots in the layer</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="143" />
      <source>SIGEF – geodésicas, azimute geodésico, área/distância no SGL</source>
      <translation>SIGEF – geodetic coordinates, geodetic azimuth, area/distance in the SGL</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="144" />
      <source>UTM – coordenadas e cálculos no plano de projeção</source>
      <translation>UTM – coordinates and calculations on the projection plane</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="145" />
      <source>Padrão de cálculo:</source>
      <translation>Calculation standard:</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="147" />
      <source>Vértice mais ao norte (sentido horário)</source>
      <translation>Northernmost vertex (clockwise)</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="148" />
      <source>Primeiro vértice da geometria (sentido horário)</source>
      <translation>First vertex of the geometry (clockwise)</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="149" />
      <source>Início da descrição:</source>
      <translation>Description starts at:</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="155" />
      <source>Distância máxima para casar o polígono com vértices e limites.</source>
      <translation>Maximum distance for matching the polygon with vertices and boundaries.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="156" />
      <source>Tolerância:</source>
      <translation>Tolerance:</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="158" />
      <source>Automático (pelo nº de vértices)</source>
      <translation>Automatic (by number of vertices)</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="161" />
      <source>Imóveis com muitos vértices precisam de folha maior para os códigos caberem. No Word, A2/A1/A0 entram reduzidos; o PDF sai no tamanho real.</source>
      <translation>Properties with many vertices need a larger sheet for the codes to fit. In Word, A2/A1/A0 are scaled down; the PDF is output at full size.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="163" />
      <source>Formato da planta:</source>
      <translation>Plan sheet size:</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="164" />
      <source>Gerar também a planta em PDF</source>
      <translation>Also generate the plan as PDF</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="170" />
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="61" />
      <source>Imagens</source>
      <translation>Images</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="172" />
      <source>Opcional. Sai no cabeçalho da planta e no topo do memorial.</source>
      <translation>Optional. Shown in the plan header and at the top of the memorial.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="181" />
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="63" />
      <source>Logo (opcional):</source>
      <translation>Logo (optional):</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="182" />
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="71" />
      <source>Pasta de saída:</source>
      <translation>Output folder:</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="185" />
      <source>Camadas e opções</source>
      <translation>Layers and options</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="190" />
      <source>Campos cinza já vêm da camada de parcelas (lotes selecionados) e não precisam ser preenchidos. Preencha só os campos brancos, se quiser; o que ficar vazio sai em branco no Word. Os dados do responsável técnico ficam salvos para a próxima vez.</source>
      <translation>Grayed-out fields already come from the parcel layer (selected lots) and do not need to be filled in. Fill in only the white fields, if you wish; anything left empty is left blank in Word. The technical manager's data is saved for next time.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="195" />
      <source>Imóvel</source>
      <translation>Property</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="197" />
      <source>Responsável técnico</source>
      <translation>Technical manager</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="227" />
      <source>Imóvel e responsável técnico</source>
      <translation>Property and technical manager</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="230" />
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="74" />
      <source>Abrir o resultado ao terminar</source>
      <translation>Open the result when finished</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="239" />
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="81" />
      <source>Avisos e resultado aparecem aqui.</source>
      <translation>Warnings and results appear here.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="243" />
      <source>Gerar Word</source>
      <translation>Generate Word</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="295" />
      <source>(da camada – coluna {}, varia por lote)</source>
      <translation>(from the layer – column {}, varies by lot)</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="296" />
      <source>Lido da camada, coluna '{}'.</source>
      <translation>Read from the layer, column '{}'.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="298" />
      <source>Vazio em parte dos lotes na coluna '{}': o que digitar vale só para eles.</source>
      <translation>Empty for some lots in column '{}': what you type applies only to them.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="299" />
      <source>Não há essa informação na camada: digite se quiser.</source>
      <translation>This information is not in the layer: type it in if you wish.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="390" />
      <source>Abrir arquivo com as camadas</source>
      <translation>Open file with the layers</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="391" />
      <source>Todos</source>
      <translation>All files</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="391" />
      <source>Dados vetoriais</source>
      <translation>Vector data</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="415" />
      <location filename="../algoritmos/memoriais/dialogo.py" line="445" />
      <source>Memorial e Planta</source>
      <translation>Memorial and Plan</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="415" />
      <source>Não encontrei camadas vetoriais nesse arquivo.</source>
      <translation>No vector layers found in this file.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="423" />
      <source>Carregadas {} camada(s) de {}.</source>
      <translation>Loaded {} layer(s) from {}.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="430" />
      <source>Escolha a camada de parcelas/lotes.</source>
      <translation>Choose the parcel/lot layer.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="432" />
      <source>A camada de parcelas precisa da coluna do lote.</source>
      <translation>The parcel layer needs the lot column.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="434" />
      <source>Escolha a camada de vértices/pontos.</source>
      <translation>Choose the vertex/point layer.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="436" />
      <source>A camada de vértices precisa da coluna com o código do vértice.</source>
      <translation>The vertex layer needs the column with the vertex code.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="438" />
      <source>A camada de limites precisa da coluna confrontante.</source>
      <translation>The boundary layer needs the adjoining owner column.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="441" />
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="137" />
      <source>Escolha uma pasta de saída que exista.</source>
      <translation>Choose an existing output folder.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="443" />
      <source>Nenhum lote selecionado. Selecione no mapa ou marque 'Todos os lotes da camada'.</source>
      <translation>No lot selected. Select on the map or check 'All lots in the layer'.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="448" />
      <source>Sem camada de limites: os confrontantes vêm dos lotes vizinhos ou ficam em branco.</source>
      <translation>No boundary layer: adjoining owners come from neighboring lots or are left blank.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="466" />
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="146" />
      <source>⚠ Não consegui abrir a imagem do logo; gerando sem logo.</source>
      <translation>⚠ Could not open the logo image; generating without a logo.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="486" />
      <source>Lendo camadas…</source>
      <translation>Reading layers…</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="499" />
      <source>✔ {}: {:.4f} ha, {} vértices</source>
      <translation>✔ {}: {:.4f} ha, {} vertices</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="500" />
      <source>, {} partes</source>
      <translation>, {} parts</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="506" />
      <source>   PDF da planta → {}</source>
      <translation>   Plan PDF → {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="508" />
      <source>{}: o Word foi gerado, mas o PDF da planta não – {}</source>
      <translation>{}: the Word file was generated, but the plan PDF was not – {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="511" />
      <source>{}: não consegui gravar (o Word está aberto com esse arquivo?).</source>
      <translation>{}: could not save (is the file open in Word?).</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="514" />
      <source>{}: erro – {}</source>
      <translation>{}: error – {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="519" />
      <source>Concluído: {} arquivo(s) em {}.</source>
      <translation>Done: {} file(s) in {}.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo.py" line="521" />
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="185" />
      <source>Erro:</source>
      <translation>Error:</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="27" />
      <source>Restaure – Memorial SIGEF (PDF → memorial em texto)  (Restaure {})</source>
      <translation>Restaure – SIGEF Memorial (PDF → memorial as text)  (Restaure {})</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="33" />
      <source>Escolha o(s) PDF(s) de memorial descritivo gerado(s) pelo SIGEF, ou um ZIP com vários. Para cada PDF sai um Word com o memorial em texto corrido, com os dados lidos do PDF.</source>
      <translation>Choose the descriptive memorial PDF(s) generated by SIGEF, or a ZIP with several. For each PDF a Word file is generated with the memorial as running text, using the data read from the PDF.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="38" />
      <source>Arquivos</source>
      <translation>Files</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="41" />
      <source>Adicionar PDF ou ZIP…</source>
      <translation>Add PDF or ZIP…</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="43" />
      <source>Limpar lista</source>
      <translation>Clear list</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="55" />
      <source>Data no fecho do memorial. Deixe vazio para sair em branco.</source>
      <translation>Date in the memorial's closing statement. Leave empty to leave it blank.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="56" />
      <source>Data do memorial:</source>
      <translation>Memorial date:</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="57" />
      <source>Incluir quadro com os dados do imóvel no início</source>
      <translation>Include a table with the property data at the beginning</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="85" />
      <source>Gerar memoriais</source>
      <translation>Generate memorials</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="96" />
      <source>Memoriais do SIGEF (PDF ou ZIP)</source>
      <translation>SIGEF memorials (PDF or ZIP)</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="97" />
      <source>Memoriais</source>
      <translation>Memorials</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="134" />
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="137" />
      <source>Memorial SIGEF</source>
      <translation>SIGEF Memorial</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="134" />
      <source>Adicione pelo menos um PDF ou ZIP.</source>
      <translation>Add at least one PDF or ZIP.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="172" />
      <source>✔ {}: {} vértices, {} → {}</source>
      <translation>✔ {}: {} vertices, {} → {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="177" />
      <source>⚠ {}: não consegui gravar (o Word está aberto?).</source>
      <translation>⚠ {}: could not save (is Word open?).</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/dialogo_sigef.py" line="182" />
      <source>Concluído: {} de {} memorial(is) em {}.</source>
      <translation>Done: {} of {} memorial(s) in {}.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/extrator.py" line="326" />
      <source>Nenhum lote para processar (verifique a seleção).</source>
      <translation>No lots to process (check the selection).</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/extrator.py" line="339" />
      <source>{}: geometria vazia, ignorado.</source>
      <translation>{}: empty geometry, skipped.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/extrator.py" line="358" />
      <source>{}: polígono com {} partes; cada parte é descrita separadamente.</source>
      <translation>{}: polygon with {} parts; each part is described separately.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/extrator.py" line="376" />
      <source>{}: parte com {} buraco(s); descrito só o perímetro externo.</source>
      <translation>{}: part with {} hole(s); only the outer perimeter is described.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/extrator.py" line="387" />
      <source>{}: parte com menos de 3 vértices ignorada.</source>
      <translation>{}: part with fewer than 3 vertices skipped.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/extrator.py" line="417" />
      <source>{}: nenhuma parte válida, ignorado.</source>
      <translation>{}: no valid part, skipped.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/extrator.py" line="420" />
      <source>{}: {} vértice(s) do polígono sem ponto correspondente na camada de vértices (tolerância {} m); o código fica em branco.</source>
      <translation>{}: {} polygon vertex(es) without a matching point in the vertex layer (tolerance {} m); the code is left blank.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/extrator.py" line="423" />
      <source>{}: sem altitude nos vértices; a altitude fica em branco.</source>
      <translation>{}: no altitude on the vertices; the altitude is left blank.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/extrator.py" line="425" />
      <source>{}: {} trecho(s) sem confrontante na camada de limites; usado o lote vizinho.</source>
      <translation>{}: {} segment(s) without an adjoining owner in the boundary layer; the neighboring lot was used.</translation>
    </message>
    <message>
      <location filename="../algoritmos/memoriais/extrator.py" line="428" />
      <source>{}: {} trecho(s) sem confrontante; ficam em branco para preencher.</source>
      <translation>{}: {} segment(s) without an adjoining owner; left blank to be filled in.</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="22" />
      <source>Toda ponta solta é nascente</source>
      <translation>Every dangling end is a spring</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="23" />
      <source>Usar direção da linha (início = nascente)</source>
      <translation>Use line direction (start = spring)</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="24" />
      <source>Usar MDE/MDS (marca a ponta mais baixa de cada rede como possível foz)</source>
      <translation>Use DEM/DSM (marks the lowest end of each network as a possible mouth)</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="50" />
      <source>Gerador de nascentes</source>
      <translation>Spring generator</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="64" />
      <source>Gera nascentes automaticamente nas cabeceiras de drenagem, considerando as pontas soltas da rede, o sentido de digitalização ou o MDE/MDS. Trata erros comuns da base de hidrografia sem alterá-la e gera camadas para conferência do resultado.</source>
      <translation>Automatically generates springs at drainage headwaters, based on the dangling ends of the network, the digitizing direction or the DEM/DSM. Handles common errors in the hydrography data without changing it and creates layers to check the result.</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="83" />
      <source>Lagos / represas (polígonos)</source>
      <translation>Lakes / reservoirs (polygons)</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="86" />
      <source>Área de abrangência (polígonos)</source>
      <translation>Area of interest (polygons)</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="89" />
      <source>Margem da área de abrangência (m) – inclui pontas em estradas e divisas</source>
      <translation>Area of interest margin (m) – includes ends on roads and property lines</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="92" />
      <source>Tolerância de conexão (m)</source>
      <translation>Connection tolerance (m)</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="95" />
      <source>Distância para suspeita de desconexão (m)</source>
      <translation>Distance to flag a suspected disconnection (m)</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="98" />
      <source>Como tratar a foz</source>
      <translation>How to handle the mouth</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="100" />
      <source>MDE ou MDS (só para o modo MDE/MDS)</source>
      <translation>DEM or DSM (DEM/DSM mode only)</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="102" />
      <source>SRC métrico para os cálculos</source>
      <translation>Metric CRS for calculations</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="104" />
      <source>Nascentes</source>
      <translation>Springs</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="106" />
      <source>Suspeitos de desconexão</source>
      <translation>Suspected disconnections</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="108" />
      <source>Possíveis fozes (para conferência)</source>
      <translation>Possible mouths (for checking)</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="123" />
      <source>Camada de linhas inválida.</source>
      <translation>Invalid line layer.</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="125" />
      <source>O modo MDE precisa de um raster de elevação.</source>
      <translation>DEM mode requires an elevation raster.</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="127" />
      <source>O SRC escolhido está em graus; as distâncias serão em graus.</source>
      <translation>The selected CRS is in degrees; distances will be in degrees.</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="177" />
      <source>A área de abrangência não tem polígonos.</source>
      <translation>The area of interest has no polygons.</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="315" />
      <source>Redes com foz fora da área, em lago ou suspeita: {}</source>
      <translation>Networks with the mouth outside the area, in a lake or suspected: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="317" />
      <source>{} pontas sem valor no MDE (fora do raster ou sem dado). Use um MDE que cubra toda a extensão dos rios.</source>
      <translation>{} ends without a DEM value (outside the raster or no data). Use a DEM that covers the full extent of the rivers.</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="335" />
      <source>Partes de linha: {} | duplicadas ignoradas: {}</source>
      <translation>Line parts: {} | duplicates ignored: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="336" />
      <source>Pares sobrepostos ignorados: {}</source>
      <translation>Overlapping pairs ignored: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="337" />
      <source>Pontas conectadas: {} | em lago: {} | fora da área: {}</source>
      <translation>Connected ends: {} | in a lake: {} | outside the area: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="339" />
      <source>Possíveis fozes marcadas: {} | suspeitas: {}</source>
      <translation>Possible mouths marked: {} | suspected: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/nascentes.py" line="340" />
      <source>Nascentes criadas: {}</source>
      <translation>Springs created: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="139" />
      <location filename="../algoritmos/ods_sigef.py" line="140" />
      <location filename="../algoritmos/ods_sigef.py" line="1485" />
      <source>ou</source>
      <translation>or</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="176" />
      <source>Dado incompatível: a camada '{}' não vem de um banco {}. Use a tabela '{}' do GeoPackage {}.</source>
      <translation>Incompatible data: layer '{}' does not come from a {} database. Use the '{}' table from the {} GeoPackage.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="182" />
      <source>Dado incompatível: a camada '{}' vem do arquivo '{}'. O ODS PRO só funciona com os bancos {} ({}).</source>
      <translation>Incompatible data: layer '{}' comes from file '{}'. ODS PRO only works with the {} databases ({}).</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="188" />
      <source>Dado incompatível: a camada '{}' é a tabela '{}' do {}, mas aqui é preciso informar a tabela '{}'.</source>
      <translation>Incompatible data: layer '{}' is the '{}' table of {}, but the '{}' table is required here.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="195" />
      <source>Dado incompatível: a tabela '{}' do {} não tem os campos: {}.</source>
      <translation>Incompatible data: the '{}' table of {} is missing the fields: {}.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="209" />
      <source>Dado incompatível: parcela, vértice e limite devem vir do mesmo banco ({}), mas foram informados arquivos diferentes.</source>
      <translation>Incompatible data: parcel, vertex and boundary must come from the same database ({}), but different files were provided.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="455" />
      <source>A camada informada para seleção por localização é inválida.</source>
      <translation>The layer provided for selection by location is invalid.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="459" />
      <source>A parcela possui geometria vazia.</source>
      <translation>The parcel has an empty geometry.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="628" />
      <source>Anel do polígono com menos de 3 vértices distintos.</source>
      <translation>Polygon ring has fewer than 3 distinct vertices.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="699" />
      <source>Z ausente ou inválido na tabela de atributos</source>
      <translation>Z missing or invalid in the attribute table</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="701" />
      <source>Z = 0 na tabela de atributos. Corrija manualmente</source>
      <translation>Z = 0 in the attribute table. Fix it manually</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="703" />
      <source>Z de baixa precisão (|Z| &lt; {}): {}. Verifique manualmente</source>
      <translation>Low-precision Z (|Z| &lt; {}): {}. Check it manually</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="707" />
      <source>Vértice '{}' (ID: {}): {}.</source>
      <translation>Vertex '{}' (ID: {}): {}.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="739" />
      <source>Erro no vértice {} ({}): o valor de "{}" ({}) está fora do intervalo (0 a 10) ou é nulo!</source>
      <translation>Error in vertex {} ({}): the value of "{}" ({}) is outside the range (0 to 10) or null!</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="746" />
      <source>Erro no vértice {} ({}): o "metodo_pos" ({}) é inválido! Verifique a lista de métodos permitidos.</source>
      <translation>Error in vertex {} ({}): "metodo_pos" ({}) is invalid! Check the list of allowed methods.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="753" />
      <source>Erro no vértice {} ({}): o "tipo_verti" ({}) é inválido! Deve ser "M", "P" ou "V".</source>
      <translation>Error in vertex {} ({}): "tipo_verti" ({}) is invalid! It must be "M", "P" or "V".</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="759" />
      <source>Erro no vértice {}: o atributo "vertice" está vazio ou nulo!</source>
      <translation>Error in vertex {}: the "vertice" attribute is empty or null!</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="765" />
      <source>Erro no vértice {}: o "código do vértice" ("{}") deve ter ao menos 7 caracteres!</source>
      <translation>Error in vertex {}: the "vertex code" ("{}") must have at least 7 characters!</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="776" />
      <source>Erro na feição limite {}: o atributo "tipo" ({}) é inválido! Verifique a lista de tipos permitidos.</source>
      <translation>Error in boundary feature {}: the "tipo" attribute ({}) is invalid! Check the list of allowed types.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="783" />
      <source>Erro na feição limite {}: o atributo "confrontan" ("{}") deve ter ao menos 3 caracteres!</source>
      <translation>Error in boundary feature {}: the "confrontan" attribute ("{}") must have at least 3 characters!</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="789" />
      <source>Confrontante</source>
      <translation>Adjoining owner (confrontante)</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="790" />
      <source>Tipo de confrontante</source>
      <translation>Adjoining owner type</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="794" />
      <source>Vértice</source>
      <translation>Vertex</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="798" />
      <source>Tipo de vértice</source>
      <translation>Vertex type</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="799" />
      <source>Método de posicionamento</source>
      <translation>Positioning method</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="820" />
      <source>camada limite, feição id {}: sem preenchimento em {}</source>
      <translation>boundary layer, feature id {}: missing values in {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="834" />
      <source>camada vertice, feição id {}{}: sem preenchimento em {}</source>
      <translation>vertex layer, feature id {}{}: missing values in {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="843" />
      <source>Atributos obrigatórios sem preenchimento (ODS não gerada):</source>
      <translation>Required attributes not filled in (ODS not generated):</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1064" />
      <source>Parte {}: ponto ({}, {}) sem vértice correspondente. Campos do vértice deixados em branco.</source>
      <translation>Part {}: point ({}, {}) has no matching vertex. Vertex fields left blank.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1075" />
      <source>Parte {}: falta o limite em sentido horário no lado ({}, {}) para ({}, {}). ODS não gerada.</source>
      <translation>Part {}: clockwise boundary missing on the side from ({}, {}) to ({}, {}). ODS not generated.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1154" />
      <source>O arquivo macro.py do plugin não possui o marcador '#table_{}'.</source>
      <translation>The plugin's macro.py file does not contain the '#table_{}' marker.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1172" />
      <source>Não foi encontrado o arquivo macro.py do plugin em:
{}</source>
      <translation>The plugin's macro.py file was not found in:
{}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1190" />
      <source>Modelo ODS do SIGEF não encontrado em:
{}</source>
      <translation>SIGEF ODS template not found in:
{}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1233" />
      <source>LibreOffice (soffice) não encontrado. Caminhos verificados:
{}</source>
      <translation>LibreOffice (soffice) not found. Paths checked:
{}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1271" />
      <source>Feche todas as janelas do LibreOffice e tente de novo. A macro precisa do LibreOffice 7.2 ou mais novo.</source>
      <translation>Close all LibreOffice windows and try again. The macro requires LibreOffice 7.2 or newer.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1273" />
      <source>No Linux, a macro precisa do suporte a Python do LibreOffice 7.2 ou mais novo. No Debian/Ubuntu instale os pacotes libreoffice-script-provider-python e python3-scriptforge (nas versões que o separam); no Fedora, libreoffice-pyuno. Depois feche o LibreOffice e tente de novo.</source>
      <translation>On Linux, the macro requires Python support in LibreOffice 7.2 or newer. On Debian/Ubuntu install the packages libreoffice-script-provider-python and python3-scriptforge (on versions that ship it separately); on Fedora, libreoffice-pyuno. Then close LibreOffice and try again.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1333" />
      <source>O LibreOffice instalado não consegue rodar a macro do ODS Pro. Está faltando:</source>
      <translation>The installed LibreOffice cannot run the ODS Pro macro. Missing:</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1335" />
      <source>suporte a macros Python no LibreOffice</source>
      <translation>Python macro support in LibreOffice</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1337" />
      <source>o módulo ScriptForge para Python (LibreOffice 7.2 ou mais novo)</source>
      <translation>the ScriptForge module for Python (LibreOffice 7.2 or newer)</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1340" />
      <source>Para instalar, rode no terminal:</source>
      <translation>To install it, run in a terminal:</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1344" />
      <source>Atualize o LibreOffice para a versão 7.2 ou mais nova.</source>
      <translation>Update LibreOffice to version 7.2 or newer.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1346" />
      <source>Depois feche todas as janelas do LibreOffice e rode o ODS Pro de novo.</source>
      <translation>Then close all LibreOffice windows and run ODS Pro again.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1478" />
      <source>{}: limite LA6 (id {}) sem polígono vizinho no lado até ({}, {}) para conferir o confrontante "{}"</source>
      <translation>{}: LA6 boundary (id {}) has no neighboring polygon on the side to ({}, {}) to check the adjoining owner "{}"</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1487" />
      <source>{}: limite LA6 (id {}): confrontante "{}" NÃO corresponde ao polígono vizinho (esperado: {})</source>
      <translation>{}: LA6 boundary (id {}): adjoining owner "{}" does NOT match the neighboring polygon (expected: {})</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1522" />
      <location filename="../algoritmos/ods_sigef.py" line="1628" />
      <source>A parcela não possui polígono para gerar a planilha.</source>
      <translation>The parcel has no polygon to generate the spreadsheet.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1542" />
      <source>Parte {}, ponto ({}, {})</source>
      <translation>Part {}, point ({}, {})</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1547" />
      <source>{}: falta o VÉRTICE (ponto) na camada vértice</source>
      <translation>{}: VERTEX (point) missing in the vertex layer</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1555" />
      <source>{}: código de vértice "{}" REPETIDO na mesma aba (já usado no ponto {})</source>
      <translation>{}: vertex code "{}" REPEATED in the same sheet (already used at point {})</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1568" />
      <source>{}: falta o LIMITE em SENTIDO HORÁRIO no lado até ({}, {}) (só existe a linha em sentido contrário, limite id {})</source>
      <translation>{}: CLOCKWISE BOUNDARY missing on the side to ({}, {}) (only the line in the opposite direction exists, boundary id {})</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1576" />
      <source>{}: falta o LIMITE em SENTIDO HORÁRIO no lado até ({}, {})</source>
      <translation>{}: CLOCKWISE BOUNDARY missing on the side to ({}, {})</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1597" />
      <source>{}: confrontante "{}" repete a denominação da parcela sem mencionar "parte" (limite id {})</source>
      <translation>{}: adjoining owner "{}" repeats the parcel name without mentioning "parte" (boundary id {})</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1605" />
      <source>{}: limite e parcela NÃO estão conectados no vértice (a linha de limite não possui nó neste ponto)</source>
      <translation>{}: boundary and parcel are NOT connected at the vertex (the boundary line has no node at this point)</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1611" />
      <source>Parcela com pendência em vértice/limite/confrontante (ODS não gerada):</source>
      <translation>Parcel has pending issues in vertex/boundary/adjoining owner (ODS not generated):</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1631" />
      <source>Partes (abas de perímetro): {}</source>
      <translation>Parts (perimeter sheets): {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1645" />
      <source>Parte {} (aba {}): {} vértices | área relativa {:.6g}</source>
      <translation>Part {} (sheet {}): {} vertices | relative area {:.6g}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1714" />
      <source>Executando macro no LibreOffice...</source>
      <translation>Running macro in LibreOffice...</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1759" />
      <source>Não foi possível remover o ODS de saída anterior:
{}
{}</source>
      <translation>Could not remove the previous output ODS:
{}
{}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1779" />
      <source>O LibreOffice não criou a planilha temporária:
{}</source>
      <translation>LibreOffice did not create the temporary spreadsheet:
{}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1794" />
      <source>A planilha temporária foi criada, mas está vazia.</source>
      <translation>The temporary spreadsheet was created, but it is empty.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1801" />
      <source>Não foi possível criar o arquivo ODS definitivo:
{}</source>
      <translation>Could not create the final ODS file:
{}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1843" />
      <source>ODS PRO - Gerador de ODS do SIGEF</source>
      <translation>ODS PRO - SIGEF ODS Generator</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1865" />
      <source>Gera planilhas ODS para o SIGEF, preenchidas automaticamente a partir das camadas parcela, vértice e limite. Aplicado em projetos com um ou poucos lotes, ou com centenas e milhares de lotes. Otimiza a etapa de processamento dos dados dos projetos de georreferenciamento de imóveis rurais.</source>
      <translation>Generates ODS spreadsheets for SIGEF, filled in automatically from the parcel, vertex and boundary layers. Suitable for projects with one or a few lots, or with hundreds and thousands of lots. Streamlines the data processing stage of rural property georeferencing projects.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1873" />
      <source>Elaborado por Dra. Ranieli dos Anjos de Souza, Dr. Valdir Moura, Maik Rodrigues, Márcio Guerra e Mychelle Novais</source>
      <translation>Developed by Dr. Ranieli dos Anjos de Souza, Dr. Valdir Moura, Maik Rodrigues, Márcio Guerra and Mychelle Novais</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1883" />
      <source>Modo de geração</source>
      <translation>Generation mode</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1885" />
      <source>Lote a lote (apenas a parcela selecionada)</source>
      <translation>Lot by lot (selected parcel only)</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1886" />
      <source>Em lote (todas as parcelas, a partir da selecionada)</source>
      <translation>Batch (all parcels, starting from the selected one)</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1895" />
      <source>Camada Parcela</source>
      <translation>Parcel layer</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1904" />
      <source>Camada Vertice</source>
      <translation>Vertex layer</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1913" />
      <source>Camada Limite</source>
      <translation>Boundary layer</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1922" />
      <source>Casas decimais das coordenadas</source>
      <translation>Coordinate decimal places</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1932" />
      <source>Casas decimais das precisões e altitude</source>
      <translation>Decimal places for precisions and altitude</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1942" />
      <source>Código do técnico executante </source>
      <translation>Surveyor code </translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1953" />
      <source>Verificar preenchimento de cota Z</source>
      <translation>Check that Z elevation is filled in</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1961" />
      <source>Perímetro multiparte</source>
      <translation>Multipart perimeter</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1969" />
      <source>Selecionar próxima parcela (apenas no modo lote a lote)</source>
      <translation>Select next parcel (lot-by-lot mode only)</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1977" />
      <source>Validar projeto completo (apenas no modo lote a lote). Se desmarcado, valida apenas a parcela atual selecionada</source>
      <translation>Validate complete project (lot-by-lot mode only). If unchecked, only the currently selected parcel is validated</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1988" />
      <source>Pasta de saída dos ODS</source>
      <translation>ODS output folder</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="1997" />
      <location filename="../algoritmos/ods_sigef.py" line="2150" />
      <source>Informe a "Pasta de saída dos ODS".</source>
      <translation>Specify the "ODS output folder".</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2031" />
      <source>Erro: Encontradas {} feição(ões) com geometria nula na camada {} (feições selecionadas na tabela de atributos). IDs: {}</source>
      <translation>Error: found {} feature(s) with null geometry in layer {} (features selected in the attribute table). IDs: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2046" />
      <location filename="../algoritmos/ods_sigef.py" line="2058" />
      <source>Feição id {}: Cota Z não preenchida ou igual a zero!</source>
      <translation>Feature id {}: Z elevation not filled in or equal to zero!</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2053" />
      <source>Feição id {}: Cota Z inválida!</source>
      <translation>Feature id {}: invalid Z elevation!</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2062" />
      <source>Feição id {}: Cota Z ({}) fora dos limites permitidos (-10 a 3000 m)!</source>
      <translation>Feature id {}: Z elevation ({}) outside the allowed limits (-10 to 3000 m)!</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2068" />
      <source>Problemas encontrados na Cota Z em {} feição(ões) da camada Vértice (feições selecionadas na tabela de atributos):
{}</source>
      <translation>Z elevation problems found in {} feature(s) of the Vertex layer (features selected in the attribute table):
{}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2092" />
      <source>Erro na feição limite {}: Ponto de coordenadas ({}, {}) da camada limite não possui correspondente na camada vértice!</source>
      <translation>Error in boundary feature {}: point at coordinates ({}, {}) in the boundary layer has no matching point in the vertex layer!</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2136" />
      <source>A camada Vértice não pode estar vazia!</source>
      <translation>The Vertex layer cannot be empty!</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2138" />
      <source>A camada Limite não pode estar vazia!</source>
      <translation>The Boundary layer cannot be empty!</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2186" />
      <source>Selecione exatamente UMA parcela na camada '{}'!</source>
      <translation>Select exactly ONE parcel in layer '{}'!</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2196" />
      <source>A parcela não possui polígono para gerar a planilha!</source>
      <translation>The parcel has no polygon to generate the spreadsheet!</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2205" />
      <location filename="../algoritmos/ods_sigef.py" line="2469" />
      <source>Partes do polígono: {} | Geometria válida: {}</source>
      <translation>Polygon parts: {} | Valid geometry: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2207" />
      <location filename="../algoritmos/ods_sigef.py" line="2471" />
      <source>sim</source>
      <translation>yes</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2208" />
      <location filename="../algoritmos/ods_sigef.py" line="2472" />
      <source>NÃO (auto-intersecção/sobreposição ignorada)</source>
      <translation>NO (self-intersection/overlap ignored)</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2223" />
      <location filename="../algoritmos/ods_sigef.py" line="2485" />
      <source>Seleção por localização - vértices: {} | limites: {}</source>
      <translation>Selection by location - vertices: {} | boundaries: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2229" />
      <source>Nenhum vértice toca a parcela!</source>
      <translation>No vertex touches the parcel!</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2231" />
      <source>Nenhum limite toca a parcela!</source>
      <translation>No boundary touches the parcel!</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2277" />
      <source>Erro ao executar a macro do LibreOffice. Verifique se a versão do seu LibreOffice ou o seu SO estão atualizados! Detalhes: {}</source>
      <translation>Error running the LibreOffice macro. Check that your LibreOffice version and your OS are up to date! Details: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2283" />
      <source>O LibreOffice não gerou a planilha ODS esperada:
{}</source>
      <translation>LibreOffice did not generate the expected ODS spreadsheet:
{}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2294" />
      <source>Falha ao selecionar vértices/limites: {}</source>
      <translation>Failed to select vertices/boundaries: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2301" />
      <source>
ODS gerada com sucesso!!
{}

&gt;----FIM DO JOB!!----&lt;
</source>
      <translation>
ODS generated successfully!!
{}

&gt;----END OF JOB!!----&lt;
</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2320" />
      <source>{} vértices selecionados automaticamente por localização.</source>
      <translation>{} vertices automatically selected by location.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2330" />
      <source>{} limites selecionados automaticamente por localização.</source>
      <translation>{} boundaries automatically selected by location.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2366" />
      <source>Parcela atual não encontrada para selecionar a próxima.</source>
      <translation>Current parcel not found when selecting the next one.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2371" />
      <source>Você está na última parcela.</source>
      <translation>You are on the last parcel.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2378" />
      <source>Próxima parcela selecionada: '{}' (ID {}).</source>
      <translation>Next parcel selected: '{}' (ID {}).</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2381" />
      <source>Não foi possível selecionar a próxima parcela: {}</source>
      <translation>Could not select the next parcel: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2395" />
      <source>O campo '{}' não existe na camada parcela.</source>
      <translation>Field '{}' does not exist in the parcel layer.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2403" />
      <source>Selecione exatamente UMA parcela na camada '{}'. Ela será o primeiro lote do processamento.</source>
      <translation>Select exactly ONE parcel in layer '{}'. It will be the first lot processed.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2409" />
      <source>Parcela inicial: {}</source>
      <translation>Starting parcel: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2426" />
      <source>Não foi possível localizar a parcela selecionada na sequência de denominação (campo '{}' vazio?).</source>
      <translation>Could not find the selected parcel in the name sequence (is field '{}' empty?).</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2433" />
      <source>Parcelas no projeto: {}</source>
      <translation>Parcels in the project: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2434" />
      <source>Parcelas a processar: {}</source>
      <translation>Parcels to process: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2435" />
      <source>Pasta de saída: {}</source>
      <translation>Output folder: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2442" />
      <source>Processamento cancelado pelo usuário.</source>
      <translation>Processing canceled by the user.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2460" />
      <source>A parcela não possui polígono válido para leitura.</source>
      <translation>The parcel has no valid polygon to read.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2491" />
      <source>Nenhum vértice toca a parcela.</source>
      <translation>No vertex touches the parcel.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2494" />
      <source>Nenhum limite toca a parcela.</source>
      <translation>No boundary touches the parcel.</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2514" />
      <source>ERRO: {}</source>
      <translation>ERROR: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2520" />
      <source>PROCESSAMENTO CONCLUÍDO</source>
      <translation>PROCESSING COMPLETE</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2521" />
      <source>ODS gerados: {}</source>
      <translation>ODS files generated: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2522" />
      <source>Erros: {}</source>
      <translation>Errors: {}</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2526" />
      <source>ERROS:</source>
      <translation>ERRORS:</translation>
    </message>
    <message>
      <location filename="../algoritmos/ods_sigef.py" line="2531" />
      <source>Nenhuma planilha foi gerada. Primeiro erro:
{}</source>
      <translation>No spreadsheet was generated. First error:
{}</translation>
    </message>
  </context>
</TS>
