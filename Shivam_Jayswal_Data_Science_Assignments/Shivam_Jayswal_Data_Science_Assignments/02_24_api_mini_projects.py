# This file creates five simple HTML mini-projects.
pages = {
"weather_ahmedabad.html": """<!doctype html><h2>Ahmedabad Weather</h2><button onclick="go()">Load</button><p id="out"></p>
<script>async function go(){const key='YOUR_OPENWEATHERMAP_API_KEY';
const r=await fetch(`https://api.openweathermap.org/data/2.5/weather?q=Ahmedabad&appid=${key}&units=metric`);
const d=await r.json();document.getElementById('out').textContent=d.main.temp+' C - '+d.weather[0].description;}</script>""",
"crypto_prices.html": """<!doctype html><h2>Bitcoin and Ethereum INR</h2><button onclick="go()">Refresh</button><pre id="out"></pre>
<script>async function go(){const r=await fetch('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=inr');
const d=await r.json();out.textContent='Bitcoin ₹'+d.bitcoin.inr+'\nEthereum ₹'+d.ethereum.inr;}</script>""",
"nasa_apod.html": """<!doctype html><h2>NASA Picture of the Day</h2><img id="pic" width="500"><h3 id="title"></h3>
<script>fetch('https://api.nasa.gov/planetary/apod?api_key=DEMO_KEY').then(r=>r.json()).then(d=>{pic.src=d.url;title.textContent=d.title;});</script>""",
"covid_country.html": """<!doctype html><h2>Country COVID Report</h2><input id="country" value="India"><button onclick="go()">Search</button><p id="out"></p>
<script>async function go(){const c=encodeURIComponent(country.value);const r=await fetch('https://disease.sh/v3/covid-19/countries/'+c);
if(!r.ok){out.textContent='Country data unavailable';return;}const d=await r.json();out.textContent=d.country+' cases: '+d.cases+'; today: '+d.todayCases;}</script>""",
"weather_bitcoin_dashboard.html": """<!doctype html><h2>Weather and Bitcoin</h2><input id="city" value="Ahmedabad"><button onclick="go()">Search</button><p id="w"></p><p id="b"></p>
<script>async function go(){const key='YOUR_OPENWEATHERMAP_API_KEY';const c=encodeURIComponent(city.value);
const [a,x]=await Promise.all([fetch(`https://api.openweathermap.org/data/2.5/weather?q=${c}&appid=${key}&units=metric`),fetch('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=inr')]);
const d=await a.json(),k=await x.json();w.textContent=d.name+': '+d.main.temp+' C, '+d.weather[0].description;b.textContent='Bitcoin ₹'+k.bitcoin.inr;}</script>"""
}
for filename,html in pages.items():
    with open(filename,"w",encoding="utf-8") as f: f.write(html)
print("Created five HTML project files. Keep them beside this Python file.")
