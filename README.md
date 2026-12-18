# sgeOdooPractiques

Comando para ssh: ssh alumne@10.20.8.153
Comando scaffold odoo:
    docker compose exec -ti odoo  odoo scaffold proves /mnt/extra-addons
    docker compose exec -ti odoo chmod 777 -R /mnt/extra-addons/proves

## Enunciado RPG 2

Pràctica: Sistema de Gestió de Joc de Rol (RPG)
Objectiu: Crear un mòdul que gestione personatges, classes, missions i habilitats, aplicant configuracions avançades de vistes per a optimitzar l'experiència d'usuari.

1. Models Suggerits
Heu de definir, com a mínim, els següents models:

rpg.personatge: El model principal de l'heroi.
rpg.classe: (ex: Guerrer, Mag, Lladre).
rpg.missio: Missions que poden realitzar.
rpg.habilitat: Habilitats especials.
2. Requisits de les Vistes list (Llista)
Tots els models han de tindre la seua pròpia vista de llista. Cal aplicar les següents configuracions repartides entre els models:

Colors de decoració: En funció de camps numèrics (ex: vida baixa) o estats.
Llista Editable: Un dels models (ex: rpg.classe) ha de permetre l'edició directa des de la llista.
Ordenació per defecte: Una llista s'ha d'ordenar automàticament per un field (ex: nivell del personatge).
Agrupació per defecte: Una llista ha d'aparèixer agrupada per un field (ex: agrupar personatges per classe).
3. Requisits de les Vistes form (Formulari)
Tots els formularis han d'estar estructurats amb les etiquetes vistes a classe.

Organització: Almenys un model (ex: rpg.personatge) ha de mostrar pestanyes (ex: Dades, Habilitats, Historial).
Relacions i Valors:
One2many amb valor per defecte: En crear una nova habilitat des del personatge, el camp de relació ha d'agafar automàticament l'ID del pare.
Many2one amb Domain: Filtra un camp (ex: en triar una missió, que sols apareguen les que estan en estat 'activa')
Widgets Específics: Heu d'implementar els següents ginys:
widget="image": Per a la foto del personatge.
widget="progressbar": Per a mostrar el progrés d'una missió o l'experiència.
widget="ribbon": Una cinta per a indicar si un personatge és 'Llegendari' (Boolean).
widget="many2many_tags": Per a mostrar les habilitats de forma compacta.
Subvistes Embedides: Un camp Many2many dins d'un formulari ha de tindre definida una vista <list> personalitzada directament dins del camp XML.
Header i Estats: Inclou un <header> que continga el camp state per a gestionar el flux de vida del personatge o missió.
Dinamisme Condicional:
Camp Ocult: Un field ha de ser invisible si no es compleix una condició (ex: camp 'mana' ocult si la classe no és 'Mag').
Camp Read-only: Un field ha de ser de sols lectura segons una condició (ex: el nom del personatge no es pot canviar si l'estat és 'Bloquejat').

## Enunciado Cartas Magic

Pràctica: Cartes de Personatge RPG (Estètica Magic)
Objectiu: Implementar dues visualitzacions Kanban (una externa i una encastada en un formulari) utilitzant HTML, CSS i QWeb per a simular el disseny de cartes col·leccionables.

1. Definició del Model (rpg.personatge)
Crea un model amb els següents camps bàsics per a la carta:

name (Char): Nom del personatge.
image (Image): Imatge de l'heroi (reescalada a 512x512).
classe (Selection): Tipus de personatge (Guerrer, Mag, etc.).
nivell (Integer): Nivell de poder.
descripcio (Text): Habilitats o "lore" del personatge.
color (Integer): Per a gestionar el color de la carta.
2. Kanban Extern (Vista Principal)
Crea una vista Kanban que es mostre en polsar el menú principal del joc.

Estructura QWeb: Dins de <t t-name="kanban-box">, dissenya un div principal amb una classe CSS personalitzada (ex: .mtg-card).
Elements de la carta:
Capçalera: Nom i nivell a la part superior.
Imatge: Utilitza la funció kanban_image() per a mostrar la foto al centre de la carta.
Cos: Un requadre inferior amb el text de la descripcio.
Funcionalitat: Fes que en polsar la carta s'òbriga el formulari d'edició (type="edit").
3. Kanban Intern (Dins del Formulari de Gremi)
Crea un segon model rpg.gremi (Guild) que tinga una relació Many2many o One2many amb els personatges.

Tasca: En la vista form del gremi, mostra els membres utilitzant el widget Kanban.
4. Estètica i CSS (Assets)
Per a aconseguir l'estètica de "carta Magic", l'alumne ha de crear un fitxer CSS en static/src/css/rpg_styles.css i registrar-lo al manifest dins del bundle web.assets_backend.

Requisits de disseny:
Bordes arrodonits i ombres (box-shadow) per a la carta.
Fons amb degradats o textures segons la classe del personatge (ex: roig per a guerrers, blau per a mags).
Tipografia: Usa una font estilitzada per al nom.
5. Accions i Menús
Configura l'acció de finestra perquè la vista per defecte siga el Kanban:

Avaluació
Per a superar la pràctica, l'alumne haurà de lliurar una captura de pantalla completa del navegador on es veja:

L'URL del seu Odoo (pot ser local o VPS).
La vista Kanban principal amb almenys 4 personatges creats.
L'evidència visual de l'estètica sol·licitada (imatges centrades, bordes de carta, colors diferenciats i descripcions visibles).
Una segona captura del formulari d'un Gremi on apareguen les cartes encastades correctament.
Nota tècnica: Recorda activar el mode desenvolupador (?debug=1) per a forçar la càrrega dels assets CSS si no apareixen immediatament.

# Enunciado Herencia

Pràctica: Sistema d'Herència per a Comandes de Restauració
Objectiu: Estendre la funcionalitat base d'una comanda per a gestionar diferents tipus de lliurament i categories de clients, utilitzant herència de classe, prototip i delegació, així com la personalització avançada d'accions i vistes.

1. Models i Herència de Model
Heu de crear un mòdul anomenat restaurant_comandes amb els següents models i relacions:

Model Base (restaurant.comanda): Conté fields com name (referència), data_comanda (Datetime) i estat (Selection: esborrany, enviat, lliurat).
Herència de Classe (Extension): Estén el model restaurant.comanda per a afegir el camp instruccions_lliurament (Text).
Requisit: Utilitza _inherit = 'restaurant.comanda' sense canviar el _name.
Herència per Prototip: Crea un model nou anomenat comanda.urgent que aprofite la definició de la comanda base però en una taula diferent.
Requisit: Utilitza _inherit = 'restaurant.comanda' i _name = 'comanda.urgent'. Afegeix el camp recàrrec_urgència (Float).
Herència per Delegació: Crea un model anomenat comanda.especial que delegue en restaurant.comanda.
Requisit: Utilitza _inherits = {'restaurant.comanda': 'comanda_id'}. Afegeix el camp regal_promocional (Char).
2. Herència i Personalització de Vistes
Herència de Vista: Modifica la vista formulari original de restaurant.comanda per a inserir el camp instruccions_lliurament després de la data.
Tècnica: Utilitza una expressió xpath amb position="after".
Vistes Específiques sense Herència: Per al model comanda.urgent, no heretes la vista; defineix una vista de llista totalment nova on les files es mostren en color roig si el recàrrec és elevat (usa decoration-danger).
Acció amb view_ids: En l'acció de finestra de comanda.urgent, especifica exactament quina vista de llista i formulari vols mostrar usant el camp view_ids per a evitar que Odoo trie les de la comanda base per prioritat.
3. Configuració de l'Acció (Actions)
Heu de configurar l'acció de finestra per a les comandes urgents amb els següents paràmetres:

Domain: L'acció sols ha de mostrar comandes on l'estat siga diferent de 'lliurat'.
Context (Default): En crear una comanda des d'aquesta acció, el camp estat ha de ser per defecte.
Filtre per defecte: A la vista de cerca (search), crea un filtre per a comandes del dia d'avui i activa'l per defecte en l'acció.
4. Herència en el Controlador (Mètodes ORM)
Dins del model comanda.urgent, sobreescriu el mètode create().

Lògica: Quan es cree una comanda urgent, el sistema ha d'afegir automàticament el prefix "URGENT/" al nom de la comanda abans de cridar al super().
5. Avaluació Remota
Per a que el professor puga avaluar la pràctica de forma automàtica via JSON-2, heu de crear un model addicional d'avaluació:

Model restaurant.avaluador:
nom_model (Char): Nom del model que heu creat (ex: comanda.urgent).
model_heretat (Char): Nom del model del qual hereta (ex: restaurant.comanda).
tipus_herencia (Selection): Opcions: 'classe', 'prototip', 'delegacio'.
Comprovació de la web de validació:

Es connectarà via API i llegirà els registres de restaurant.avaluador.
Per a cada registre, inspeccionarà el model indicat usant l'ORM per a verificar si l'atribut _inherit o _inherits coincideix amb el tipus d'herència declarat.
Intentarà crear una comanda urgent per a verificar si el controlador ha afegit el prefix correctament.
Consultarà l'acció de finestra per a validar el domain i el search_default.
Requisits d'entrega:

Pujar el mòdul al repositori Git.
Proporcionar l'adreça IP del VPS on corre Odoo en Docker i una API Key vàlida.
