-- Labels for the Caretaker Kit settings page, in the languages used by the winch displays.
-- Rows: group, field, short description, full description, developer tools.
local screen = require("shipnet.screen_text")
local rows = {
    en={"Advanced cabinet","Cabinet capacity",
        "Weight limit of the Winch Automator Advanced cabinet. The normal limit is 50 kg.",
        "Applies immediately. If the cabinet already holds more than the new limit, its contents stay inside and automatic unloading waits for free space.",
        "Developer tools"},
    de={"Schrank (Advanced)","Schrankkapazität",
        "Gewichtsgrenze des Schranks von Winch Automator Advanced. Normal sind 50 kg.",
        "Gilt sofort. Liegt bereits mehr im Schrank, bleibt der Inhalt erhalten und das automatische Entladen wartet auf freien Platz.",
        "Entwicklerwerkzeuge"},
    ["es-ES"]={"Armario Advanced","Capacidad del armario",
        "Límite de peso del armario de Winch Automator Advanced. Lo normal son 50 kg.",
        "Se aplica al instante. Si el armario ya contiene más, su contenido se conserva y la descarga automática espera a que haya espacio.",
        "Herramientas de desarrollo"},
    ["es-419"]={"Gabinete Advanced","Capacidad del gabinete",
        "Límite de peso del gabinete de Winch Automator Advanced. Lo normal son 50 kg.",
        "Se aplica de inmediato. Si el gabinete ya contiene más, su contenido se conserva y la descarga automática espera a que haya espacio.",
        "Herramientas de desarrollo"},
    fi={"Advanced-kaappi","Kaapin kapasiteetti",
        "Winch Automator Advanced -laitteen kaapin painoraja. Tavallinen raja on 50 kg.",
        "Tulee voimaan heti. Jos kaapissa on jo enemmän, sisältö säilyy ja automaattinen purku odottaa vapaata tilaa.",
        "Kehittäjän työkalut"},
    fr={"Armoire Advanced","Capacité de l’armoire",
        "Limite de poids de l’armoire du Winch Automator Advanced. La limite normale est de 50 kg.",
        "S’applique immédiatement. Si l’armoire contient déjà plus, son contenu est conservé et le déchargement automatique attend qu’il y ait de la place.",
        "Outils de développement"},
    it={"Armadietto Advanced","Capacità dell’armadietto",
        "Limite di peso dell’armadietto di Winch Automator Advanced. Il limite normale è 50 kg.",
        "Si applica subito. Se l’armadietto contiene già di più, il contenuto resta al suo posto e lo scarico automatico attende che ci sia spazio.",
        "Strumenti di sviluppo"},
    ja={"Advancedの収納庫","収納庫の容量",
        "Winch Automator Advancedの収納庫の重量上限です。通常は50 kgです。",
        "すぐに反映されます。新しい上限を超える中身はそのまま残り、空きができるまで自動荷下ろしは待機します。",
        "開発者ツール"},
    pl={"Szafka Advanced","Pojemność szafki",
        "Limit wagi szafki Winch Automator Advanced. Zwykły limit to 50 kg.",
        "Działa od razu. Jeśli w szafce jest już więcej, zawartość zostaje, a automatyczny rozładunek czeka na wolne miejsce.",
        "Narzędzia deweloperskie"},
    ["pt-BR"]={"Armário Advanced","Capacidade do armário",
        "Limite de peso do armário do Winch Automator Advanced. O normal é 50 kg.",
        "Vale na hora. Se o armário já tiver mais do que isso, o conteúdo é mantido e a descarga automática espera haver espaço.",
        "Ferramentas de desenvolvimento"},
    ru={"Шкаф Advanced","Вместимость шкафа",
        "Предельный вес шкафа Winch Automator Advanced. Обычный предел — 50 кг.",
        "Действует сразу. Если в шкафу уже лежит больше нового предела, содержимое останется на месте, а автоматическая выгрузка подождёт свободного места.",
        "Инструменты разработчика"},
    ["sv-FI"]={"Advanced-skåp","Skåpets kapacitet",
        "Viktgräns för skåpet i Winch Automator Advanced. Den normala gränsen är 50 kg.",
        "Gäller direkt. Om skåpet redan innehåller mer ligger innehållet kvar och den automatiska urlastningen väntar på ledigt utrymme.",
        "Utvecklarverktyg"},
    uk={"Шафа Advanced","Місткість шафи",
        "Гранична вага шафи Winch Automator Advanced. Звичайна межа — 50 кг.",
        "Діє одразу. Якщо в шафі вже більше за нову межу, вміст залишиться на місці, а автоматичне вивантаження зачекає на вільне місце.",
        "Інструменти розробника"},
    ["zh-Hans"]={"Advanced 储物柜","储物柜容量",
        "Winch Automator Advanced 储物柜的重量上限。正常上限为 50 千克。",
        "立即生效。如果柜内物品已超过新上限，物品会保留，自动卸货会等到有空位时再继续。",
        "开发者工具"},
}
local keys = {"cabinet", "capacity", "capacityShort", "capacityHelp", "debugTools"}
local M = {catalogs={}}
for tag, row in pairs(rows) do
    local catalog = {kg=screen.kilogram(tag), windowSettings=screen.settingsPrompt(tag)}
    for i, key in ipairs(keys) do catalog[key] = row[i] end
    M.catalogs[tag] = catalog
end

return M
