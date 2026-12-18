<p align="center"><img src="docs/images/logo.png" width="200" alt="Restaure"></p>

# Restaure — Plugin para QGIS

![QGIS](https://img.shields.io/badge/QGIS-3.16%20a%204.x-589632?logo=qgis&logoColor=white)
![Plataforma](https://img.shields.io/badge/plataforma-Processing-blue)
[![Licença: GPL v3](https://img.shields.io/badge/licença-GPL--3.0-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)

Plugin QGIS para processamento de dados de georreferenciamento de imóveis rurais, conforme normas do Manual Técnico para Georreferenciamento de Imóveis Rurais - 2ª edição do INCRA, e regularização ambiental segundo Código Florestal (Lei 12.651/2012).

O Plugin Restaure reúne algoritmos de geoprocessamento na **Caixa de Ferramentas de Processamento** do QGIS, no provedor **Restaure**.

---

## Sumário

- [Ferramentas disponíveis](#ferramentas-disponíveis)
- [Instalação e uso](#instalação-e-uso)
- [Requisitos gerais](#requisitos-gerais)
- [Detalhes das ferramentas](#detalhes-das-ferramentas)
  - [ODS PRO - Gerador de ODS do SIGEF](#ods-pro---gerador-de-ods-do-sigef)
  - [Memorial e Planta](#memorial-e-planta)
  - [Memorial SIGEF - PDF para texto corrido](#memorial-sigef---pdf-para-texto-corrido)
  - [Gerador de APP](#gerador-de-app)
  - [Gerador de Nascentes](#gerador-de-nascentes)
  - [Geodatabase SIGEF - Importar dados do Geoportal](#geodatabase-sigef---importar-dados-do-geoportal)
  - [Painel de medidas ao vivo](#painel-de-medidas-ao-vivo)
- [Fluxo de trabalho sugerido](#fluxo-de-trabalho-sugerido)
- [Aviso importante](#aviso-importante)
- [Desenvolvedores e Colaboradores](#desenvolvedores-e-colaboradores)
- [Redes sociais e suporte](#redes-sociais-e-suporte)
- [Licença](#licença)

---

## Ferramentas disponíveis

| Ferramenta | Finalidade | Localização na Caixa de Ferramentas |
|---|---|---|
| [Gerador de Nascentes](#gerador-de-nascentes) | Identifica possíveis nascentes a partir de redes de drenagem e aponta suspeitas de desconexão e possíveis fozes. | Restaure → 2. Regularização Ambiental → Gerador de nascentes |
| [Gerador de APP](#gerador-de-app) | Delimita Áreas de Preservação Permanente (APP) e analisa classes ambientais por lote. | Restaure → 2. Regularização Ambiental → Gerador de APP |
| [ODS PRO - Gerador de ODS do SIGEF](#ods-pro---gerador-de-ods-do-sigef) | Gera as planilhas ODS do SIGEF a partir das camadas parcela, vértice e limite do GeoDataBase ou GeoRural, parcela a parcela ou em lote (requer LibreOffice). | Restaure → 1. Georreferenciamento → ODS PRO - Gerador de ODS do SIGEF |
| [Memorial e Planta](#memorial-e-planta) | Gera o memorial descritivo em texto corrido, a tabela de coordenadas e a planta no layout do SIGEF (Word e PDF, A4 a A0) a partir das camadas de parcela, vértices e limites de qualquer banco. | Restaure → 1. Georreferenciamento → Memorial e Planta (Word e PDF) |
| [Memorial SIGEF - PDF para texto corrido](#memorial-sigef---pdf-para-texto-corrido) | Lê o PDF do memorial gerado pelo SIGEF (um, vários ou ZIP) e escreve o memorial em texto corrido no Word. | Restaure → 1. Georreferenciamento → Memorial SIGEF - PDF para texto corrido |
| [Geodatabase SIGEF - Importar dados do Geoportal](#geodatabase-sigef---importar-dados-do-geoportal) | Importa parcelas do SIGEF pelo Geoportal do INCRA (por código ou por área), gera os limites com confrontantes e importa planilhas ODS. | Restaure → 1. Georreferenciamento → Geodatabase SIGEF - Importar dados do Geoportal |
| [Painel de medidas ao vivo](#painel-de-medidas-ao-vivo) | Caixinha sobre o mapa com área (ha) e perímetro (km) em tempo real, no SRC escolhido e no SGL (como o SIGEF), com a diferença. | Restaure → 3. Ferramentas úteis → Painel de medidas ao vivo |

> Novas ferramentas serão acrescentadas a esta tabela conforme forem publicadas.

---

## Instalação e uso

1. No QGIS, abra **Complementos → Gerenciar e Instalar Complementos**, procure por **Restaure** e clique em **Instalar**.
2. Abra a **Caixa de Ferramentas de Processamento** (`Ctrl+Alt+T`).
3. Localize o provedor **Restaure**, abra o grupo desejado (**1. Georreferenciamento**, **2. Regularização Ambiental** ou **3. Ferramentas úteis**) e escolha a ferramenta
4. Selecione as camadas de entrada, ajuste os parâmetros e execute o algoritmo.

> O **Geodatabase SIGEF**, o **Memorial e Planta**, o **Memorial SIGEF** e o **Painel de medidas ao vivo** também abrem pelo menu **Complementos → Restaure**.

> Algumas ferramentas precisam de internet: o Gerador de APP, na primeira execução, para baixar a tabela de módulos fiscais do INCRA (se ela não for informada), e o Geodatabase SIGEF, para consultar o Geoportal do INCRA.

---

## Requisitos gerais

- **QGIS** com o provedor de Processamento habilitado.
- Camadas em **sistema de coordenadas projetado, com unidades em metros**, cobrindo toda a área de estudo.
- Conferência prévia da estrutura dos dados e dos atributos exigidos por cada ferramenta.

Os dados de entrada específicos de cada ferramenta estão descritos nas seções abaixo.

---

## Detalhes das ferramentas

### ODS PRO - Gerador de ODS do SIGEF

Ferramenta para processamento de dados de projetos de georreferenciamento, baseada no **Manual Técnico para Georreferenciamento de Imóveis Rurais (MTGIR)** atualizado do INCRA. Automatiza a criação da planilha ODS do SIGEF, integrando-se diretamente ao QGIS e utilizando macros para preencher a planilha com os dados extraídos das camadas de vértice, limite e parcela.

> **Importante:** as camadas parcela, vértice e limite precisam ser as tabelas `parcela`, `vertice` e `limite` de um banco **`GeoDataBase.gpkg`** ou **`GeoRural.gpkg`**, com os campos exigidos, e as três precisam vir **do mesmo arquivo**. Camadas de outra origem são recusadas.

**Funcionalidades**

- Seleção de lotes para gerar as ODS em grande volume.
- Denominação da ODS no padrão SIGEF.
- Definição de partes em lotes multiparte.
- Correção de altitudes já contidas no SIGEF, de lotes confrontantes.

**Dados de entrada**

| Dado | Obrigatório | Observação |
|---|---|---|
| Modo de geração | Sim | **Lote a lote** (apenas a parcela selecionada) ou **Em lote** (todas as parcelas, a partir da selecionada: após o primeiro lote, o sistema assume o controle e gera as demais ODS em sequência de numeração). |
| Camada parcela | Sim | Polígono do imóvel levantado (GeoDataBase ou GeoRural). |
| Camada vértice | Sim | Pontos de mudança de direção e interseções da linha limítrofe (GeoDataBase ou GeoRural). |
| Camada limite | Sim | Linhas que definem as confrontações (GeoDataBase ou GeoRural). |
| Casas decimais das coordenadas | Sim | Padrão 3 (mínimo 3). |
| Casas decimais das precisões e altitude | Sim | Padrão 2 (mínimo 2). |
| Código do técnico executante | Opcional | Ex.: `ALS`. Vértices cujo código contém esse texto têm a altitude preenchida com 2 casas decimais; vértices de **outros** códigos (certificações vizinhas) usam a cota Z da camada vértice com todas as casas, como constam no SIGEF. Vazio = desativado. |
| Verificar preenchimento de cota Z | Opcional | Marcado por padrão. |
| Perímetro | Opcional | Desliga a conferência do nome do confrontante nos limites **LA6** (útil em perímetros, onde o nome pode ser diferente do polígono vizinho). Desmarcado por padrão. |
| Selecionar próxima parcela | Opcional | Só no modo lote a lote. Marcado por padrão. |
| Validar projeto completo | Opcional | Só no modo lote a lote. Se desmarcado, valida apenas a parcela selecionada. |
| Pasta de saída das ODS | Sim | Cada ODS é salva conforme a coluna `denominacao`, corrigida conforme as exigências do SIGEF. |

**Resultados**

Uma planilha ODS por lote, com o nome tirado da coluna `denominacao`. Em lotes multiparte, cada parte vai para uma aba `perimetro_N` da mesma planilha.

**Observações**

Requer **LibreOffice**. Para os atributos de cada camada do banco, o passo a passo e as demais opções, veja a página [ODS PRO](https://github.com/Restaure-brasil/restaure/wiki/ODS-PRO) na wiki.

> 💡 Baseado na ferramenta *GeoRural para Planilha ODS*, do plugin [GeoINCRA](https://github.com/OpenGeoOne/GeoINCRA) ([GeoOne](https://geoone.com.br/)).

---

### Memorial e Planta

Gera, para cada lote (os selecionados ou todos da camada), um **Word** com o memorial descritivo em texto corrido no modelo do SIGEF, a tabela de coordenadas, altitudes, azimutes, distâncias e confrontações e a **planta** no layout da planta do SIGEF. A planta também sai em **PDF**, no tamanho real da folha. Abre pela Caixa de Ferramentas (**1. Georreferenciamento**) ou por **Complementos → Restaure → Georreferenciamento**.

**Funcionalidades**

- Funciona com qualquer banco (GeoRural, GeoPackage próprio, shapefile). As camadas e colunas são reconhecidas pelo nome e podem ser trocadas na janela.
- Lê os dados do imóvel da camada, incluindo as listas de valores do QGIS (ex.: natureza = 1 vira "Assentamento"). Os campos que já vêm da camada ficam cinza na janela; só o que faltar precisa ser digitado, e o que ficar vazio sai em branco no documento.
- Descreve separadamente cada parte de imóveis com várias partes, com sua área e seu perímetro.
- Cálculo no padrão SIGEF (geodésico, área e distâncias no SGL) ou em UTM.
- Planta com formato automático de **A4 a A0**, conforme o número de vértices, com os códigos sem sobreposição e prioridade para os marcos. Logo opcional.

**Dados de entrada**

| Camada | Geometria | Obrigatório | Opcional |
|---|---|---|---|
| Parcela | Polígono ou multipolígono | Identificação do lote (ex.: `denominacao`, `lote`) | Dados do imóvel (proprietário, município, natureza, matrícula, SNCR etc.) |
| Vértices | Ponto | Código do vértice | Altitude (coluna `z` ou Z da geometria) |
| Limites | Linha | Confrontante | Tipo de limite (LA1–LA7, LN1–LN6 ou texto) e coluna `Lote` |

A camada de limites é opcional. Os dados do responsável técnico, o logo e a pasta de saída são informados na janela e ficam guardados para as próximas vezes.

**Como o memorial é montado**

- **Vértices:** os vértices do polígono são casados com os pontos da camada de vértices pelo código, dentro de uma tolerância.
- **Altitude:** vale a coluna de altitude; se ela estiver vazia, usa o Z da geometria.
- **Confrontantes:** vêm da camada de limites. Quando dois lotes têm linhas sobrepostas (ex.: a cerca de um e o carreador do vizinho), a ferramenta escolhe a linha do próprio lote pela coluna `Lote` ou pelo sentido da linha. Sem a camada de limites, o confrontante vem do lote vizinho.
- **Trecho sem confrontante:** fica em branco no memorial, e o log avisa.

**Resultados**

- **Word (.docx):** memorial, tabela e planta, um arquivo por lote.
- **PDF da planta**, no tamanho da folha escolhida.

**Observações**

Se o plugin avulso **Memoriais Restaure** (pasta `memorial_planta`) estiver instalado, desinstale-o; senão as ferramentas aparecem duas vezes no menu.

---

### Memorial SIGEF - PDF para texto corrido

Lê o PDF do memorial descritivo gerado pelo SIGEF e escreve o mesmo memorial em **texto corrido**, num Word A4. Abre pela Caixa de Ferramentas (**1. Georreferenciamento**) ou por **Complementos → Restaure → Georreferenciamento**.

**Funcionalidades**

- Aceita um PDF, vários PDFs ou um ZIP com vários memoriais, misturados na mesma lista.
- Usa os valores do PDF (coordenadas, altitudes, azimutes e distâncias) **sem recálculo**, para bater com o documento do SIGEF.
- Lê cada célula da tabela pela posição na página: a marca d'água, o rodapé e o número da página são descartados, e as linhas sob a marca d'água saem normais.
- Confere se cada segmento termina no vértice da linha seguinte. Se uma linha for lida errada ou pulada, o log avisa (ex.: `linha 15: o segmento vai para ALS-V-…, mas a linha seguinte é …`).

**Dados de entrada**

| Dado | Obrigatório | Observação |
|---|---|---|
| PDFs ou ZIP | Sim | Memoriais descritivos gerados pelo SIGEF. |
| Data do fecho | Opcional | Vem com a data de hoje e pode ser apagada. |
| Quadro com os dados do imóvel | Opcional | Liga ou desliga o quadro no início do documento. |
| Logo | Opcional | Imagem no topo do documento. |
| Pasta de saída | Sim | Onde os arquivos Word são salvos. |

**Resultados**

Um Word por PDF, chamado `Memorial - <denominação>.docx`, com o logo e o quadro com os dados do imóvel (se escolhidos), a descrição do perímetro em texto corrido, o fecho com local e data e a assinatura do responsável técnico.

**Observações**

A leitura de PDF usa a biblioteca **pypdf**, que já vem no Restaure; não é preciso instalar nada. Se aparecer aviso de linha no log, confira aquela linha no PDF original: pode ser outra marca d'água sobre a tabela ou um PDF fora do padrão do SIGEF.

---

### Gerador de APP

Algoritmo que auxilia na delimitação de **Áreas de Preservação Permanente (APP)** e na análise de classes ambientais por lote. Combina dados hidrográficos, limites dos lotes e um raster temático para produzir camadas geoespaciais e indicadores de apoio ao diagnóstico ambiental.

**Funcionalidades**

- Delimitação de APPs associadas a rios, lagos, lagoas e nascentes.
- Consideração de informações ambientais classificadas em raster.
- Cálculo de áreas e indicadores ambientais por lote e por APP.
- Identificação de informações relacionadas a módulos fiscais e à recomposição ambiental.
- Geração de camadas vetoriais para visualização e análise no QGIS.

**Dados de entrada**

| Dado | Obrigatório | Observação |
|---|---|---|
| Hidrografia em linhas | Sim | Rios e córregos. |
| Campo com a largura do curso d'água (m) | Opcional | Campo numérico da hidrografia. Sem ele, todos os cursos são tratados como menores que 10 m (APP de 30 m). |
| Rios / lagos / lagoas em polígono | Opcional | Informe o **campo delimitador**, cujos valores devem ser `rio` ou `lago`. |
| Nascentes (pontos) | Opcional | Pode ser gerada pelo Gerador de Nascentes. |
| Lotes / imóveis (polígonos) | Sim | Limites dos imóveis/lotes. |
| Campo com o nome do município | Sim | Campo de texto dos lotes, escrito igual ao da tabela do INCRA. |
| Tabela de módulos fiscais | Opcional | **PDF do INCRA ou CSV**. Se ficar vazia, o plugin usa a cópia salva ou baixa o PDF do INCRA. |
| Raster de classes | Sim | Raster temático com os códigos abaixo. |
| Eliminar ilhas menores que (ha) | Opcional | Absorve manchas pequenas do raster na classe vizinha; a formação florestal nunca é apagada. Padrão 0 (não filtra). |
| Suavizar bordas da zona consolidada | Opcional | De 0 a 5 iterações. Padrão 0. |
| Calcular áreas pelo vetor | Opcional | Vetoriza o raster e calcula as áreas pela geometria, em vez da contagem de pixels. Desmarcado por padrão. |

**Códigos do raster de classes**

| Código | Classe |
|---|---|
| 1 | Formação florestal |
| 2 | Área consolidada |
| 3 | Corpo hídrico |
| 4 | Passivo |
| 5 | Floresta em regeneração |

> Os códigos e os raios de APP de nascente (50 m cheia e 15 m na escadinha) podem ser alterados nos **parâmetros avançados**.

**Resultados**

- **APP por lote**: classes dentro da APP e checagem do Art. 61-B.
- **Classes do lote inteiro**: área de cada classe por lote.
- **APP cheia** (Art. 4º, sem escadinha): opcional, só para visualização e comparação.

**Observações**

Confira também as orientações do **Programa de Regularização Ambiental (PRA)** do seu estado; veja o [Aviso importante](#aviso-importante).

---

### Gerador de Nascentes

Ferramenta que identifica automaticamente **possíveis nascentes** a partir de redes de drenagem. Analisa as extremidades das linhas hidrográficas e pode utilizar lagos, áreas de abrangência e modelos de elevação para apoiar a identificação de pontos que precisam de conferência.

**Funcionalidades**

- Geração automática de pontos em extremidades desconectadas da rede de drenagem.
- Identificação de possíveis falhas de conexão na hidrografia.
- Consideração de lagos, lagoas e represas para evitar classificar determinadas conexões como nascentes.
- Uso opcional de modelos digitais de elevação ou superfície para indicar possíveis fozes.
- Geração de camadas separadas para nascentes, suspeitas de desconexão e possíveis fozes.

**Dados de entrada**

| Dado | Obrigatório | Observação |
|---|---|---|
| Hidrografia (linhas) | Sim | Rios e córregos. |
| Lagos / represas (polígonos) | Opcional | Evita marcar como nascente as pontas que tocam lagos e represas. |
| Área de abrangência (polígonos) | Opcional | Limita a área de análise. |
| Margem da área de abrangência (m) | Sim | Padrão 20 m. Inclui pontas que caem em estradas e divisas, junto ao limite. |
| Tolerância de conexão (m) | Sim | Padrão 1 m. Pontas mais próximas que isso são consideradas conectadas. |
| Distância para suspeita de desconexão (m) | Sim | Padrão 20 m. Pontas a até essa distância de outra linha viram "suspeitas". |
| Como tratar a foz | Sim | Ver os modos abaixo. |
| MDE ou MDS | Opcional | Só para o modo MDE/MDS. |
| SRC métrico para os cálculos | Sim | Padrão **EPSG:31980** (UTM 20S). **Troque para o fuso da sua área.** |

**Modos de tratar a foz**

- **Toda ponta solta é nascente.**
- **Usar direção da linha:** o início de cada linha é a nascente (exige linhas digitalizadas no sentido da corrente).
- **Usar MDE/MDS:** a ponta mais baixa de cada rede vira possível foz.

**Resultados**

- **Nascentes**
- **Suspeitos de desconexão**
- **Possíveis fozes** (para conferência)

**Observações**

As extremidades desconectadas da hidrografia **nem sempre representam nascentes reais**: também podem resultar de erros de digitalização, linhas incompletas ou rios cortados nos dados de entrada. Revise a camada de suspeitas e, quando utilizado, confira o resultado de possíveis fozes.

---

### Geodatabase SIGEF - Importar dados do Geoportal

Janela que busca **parcelas certificadas do SIGEF** no Geoportal do INCRA e gera as camadas no projeto. Abre pela Caixa de Ferramentas (**1. Georreferenciamento**) ou por **Complementos → Restaure → Georreferenciamento**.

**Funcionalidades**

- Busca por **códigos** (cole links, textos ou planilhas: os códigos são encontrados sozinhos) ou por **área de referência** (camada de polígonos ou área visível do mapa).
- Gera **parcelas** e **limites com confrontantes**; trechos sem vizinha cadastrada ficam como "Limite a definir".
- **Base salva**: cada consulta fica guardada no perfil do QGIS e é usada quando o Geoportal estiver fora do ar. Pode ser baixada para uma região ou para o Brasil inteiro.
- Importa **planilhas ODS do SIGEF** (uma, várias ou ZIPs) em vértices, limites e parcelas, apontando vértices com coordenadas diferentes entre planilhas.
- Salva opcionalmente em **GeoPackage** e já aplica estilo e a ação "Abrir no SIGEF".

**Observações**

A busca usa o serviço público do Geoportal do INCRA e precisa de internet; sem conexão, vale a base salva, que só tem as parcelas já consultadas ou baixadas antes.

---

### Painel de medidas ao vivo

Caixinha flutuante sobre o mapa que mostra, em tempo real, a **área (ha)** e o **perímetro (km)** no SRC escolhido e no **SGL – Sistema Geodésico Local** (como o SIGEF calcula), com a diferença entre os dois. Abre pela Caixa de Ferramentas (**3. Ferramentas úteis**) ou por **Complementos → Restaure → Ferramentas úteis**.

**Funcionalidades**

- Escolhe sozinha o que medir: com uma camada em edição, as feições criadas ou alteradas nessa edição; com seleção, a seleção; sem nada disso, o total da camada ativa.
- SRC à escolha: UTM com fuso automático, SRC da camada ou qualquer outro.
- SGL com origem na média das coordenadas geocêntricas dos vértices, como no Manual Técnico de Posicionamento do INCRA.
- Avisa uma vez por sessão as camadas sem altitude (z) e oferece preenchê-las.

**Altitude (z) dos vértices**

Ordem usada no SGL: Z da geometria → camada de vértices → média da feição → altitude fixa → 0. Na camada de vértices, a **coluna `z` vale mais** que o Z da geometria, e o ponto precisa estar a até **1 cm** do vértice. Z vazio ou 0 conta como sem altitude.

**Observações**

Nada é salvo automaticamente: quando o painel preenche o z, as camadas ficam em edição para conferência. Clique com o botão direito na caixinha para escolher o SRC, a camada de vértices, a altitude fixa, copiar os valores ou fechar.

---

## Fluxo de trabalho sugerido

As ferramentas podem ser usadas de forma independente, mas se complementam:

**Georreferenciamento**

1. Use o **Geodatabase SIGEF** para trazer as parcelas certificadas vizinhas e os limites com confrontantes.
2. Monte o levantamento nas tabelas `parcela`, `vertice` e `limite` do `GeoDataBase.gpkg` ou do `GeoRural.gpkg`.
3. Confira área e perímetro no SGL com o **Painel de medidas ao vivo**.
4. Gere as planilhas com o **ODS PRO**.
5. Gere o memorial descritivo e a planta com o **Memorial e Planta**. Depois da certificação, use o **Memorial SIGEF** para passar o PDF do memorial do SIGEF para texto corrido.

**Regularização ambiental**

1. **Prepare e valide a hidrografia** (linhas, lagos, área de abrangência).
2. Execute o **Gerador de Nascentes** e revise as camadas de nascentes, suspeitas e fozes.
3. Use a camada de nascentes validada, junto com lotes, hidrografia e raster de classes, no **Gerador de APP**.
4. Confira os resultados e a legislação aplicável antes de utilizá-los em produtos técnicos ou processos oficiais.

---

## Aviso importante

As ferramentas do Plugin Restaure são de **apoio técnico**. Elas **não substituem** a avaliação de profissional habilitado, a validação técnica dos dados de entrada nem a análise do órgão ambiental ou fundiário competente. Verifique sempre dados, parâmetros e legislação vigente (normas técnicas do INCRA, Lei nº 12.651/2012 e regras estaduais do PRA) antes de utilizar os resultados.

Para instruções detalhadas sobre atributos, parâmetros, regras de cálculo, fluxo de revisão e solução de problemas, consulte o manual completo ou o material de treinamento de cada ferramenta.

---

## Desenvolvedores e Colaboradores

### Desenvolvedores

O Plugin Restaure é desenvolvido por:

| Desenvolvedor | LinkedIn |
|---|---|
| **Dra. Ranieli dos Anjos** | [![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ranieli-dos-anjos-de-souza-5a291b32/) |
| **Dr. Valdir Moura** | [![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/valdir-moura-181a7b14) |
| **Carolina Potratz** | [![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/carolina-potratz-giraldello) |
| **Fernanda Gessner** | [![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/fernanda-guerra-086334449) |
| **Maik Rodrigues** | [![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/maikrodriguess/) |
| **Márcio Guerra** | [![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/m%C3%A1rcio-guerra-69b8833b3) |
| **Mychelle Novais** | [![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/mychelle-novais/) |

### Colaboradores

| Colaborador | Organização | Contribuição | LinkedIn |
|---|---|---|---|
| **Leandro França** | [GeoOne](https://geoone.com.br/) | A ferramenta *GeoRural para Planilha ODS*, do plugin [GeoINCRA](https://github.com/OpenGeoOne/GeoINCRA), foi a base do **ODS PRO** | [![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/geoleandrofranca/) |

### Agradecimentos

O **ODS PRO** foi desenvolvido a partir da ferramenta **GeoRural para Planilha ODS**, que faz parte do plugin [**GeoINCRA**](https://github.com/OpenGeoOne/GeoINCRA) da [GeoOne](https://geoone.com.br/). Agradecemos a Leandro França e à equipe da GeoOne pela ferramenta e pela contribuição à comunidade QGIS.

---

## Redes sociais e suporte

Acompanhe a ONG Restaure nas redes sociais para ficar por dentro de novidades, lançamentos de ferramentas e conteúdos sobre georreferenciamento e regularização ambiental:

[![LinkedIn](https://img.shields.io/badge/LinkedIn-restaure__br-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/company/restaure_br)
[![Instagram](https://img.shields.io/badge/Instagram-@restaure__br-E4405F?logo=instagram&logoColor=white)](https://www.instagram.com/restaure_br)

**Contato** — Para dúvidas, parcerias ou outros assuntos, envie um e-mail:

[![E-mail](https://img.shields.io/badge/E--mail-restaurear@gmail.com-EA4335?logo=gmail&logoColor=white)](mailto:restaurear@gmail.com)

**Treinamentos** — Quer capacitar você ou sua equipe no uso das ferramentas do Restaure? Fale com a gente pelo WhatsApp:

[![WhatsApp](https://img.shields.io/badge/WhatsApp-Treinamentos-25D366?logo=whatsapp&logoColor=white)](https://wa.me/5569993512657)

**Erros e sugestões** — Encontrou um problema ou tem uma ideia de melhoria? Abra uma *issue* no GitHub:

[![GitHub Issues](https://img.shields.io/badge/GitHub-Erros%20e%20sugestões-181717?logo=github&logoColor=white)](https://github.com/Restaure-brasil/restaure/issues)

---

## Licença

Este projeto é distribuído sob a licença **GNU General Public License v3.0 (GPL-3.0)**. Consulte o arquivo [LICENSE](LICENSE) para o texto completo.
