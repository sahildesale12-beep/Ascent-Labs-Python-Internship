const STORAGE = {
  playlist: 'ascent_playlist_v1',
  slang: 'ascent_slang_v1',
  diary: 'ascent_diary_v1'
};

const starterSlang = {
  'Bunk': 'To skip a class or lecture, usually with friends.',
  'Proxy': 'Marking attendance for a friend who is not present.',
  'Mess': 'The dining area where hostel students have their meals.',
  'Day scholar': 'A student who travels to college and does not stay in the hostel.',
  'Hostelite': 'A student who lives in the college hostel.',
  'Viva': 'An oral examination where a student answers questions about a subject or project.',
  'Internals': 'Tests or assessments held during the semester, before the final examination.',
  'All-nighter': 'Staying awake through the night to study or finish an assignment.',
  'Submission': 'The work or assignment that a student has to hand in.',
  'Jugaad': 'A quick, creative way to solve a problem using what is available.',
  'CR': 'Short for Class Representative, a student who shares information between the class and faculty.',
  'Night canteen': 'A food counter or canteen that stays open late for students.'
};

const magicAnswers = {
  Classic: ['It is certain.', 'Without a doubt.', 'Yes, definitely!', 'You can count on it.', 'Most likely.', 'Outlook looks good.', 'Reply hazy, try again.', 'Ask again later.', 'Cannot predict that right now.', "Don't count on it.", 'My reply is no.', 'Very doubtful.'],
  Funny: ['Only if you bring snacks!', 'The universe says: maybe after lunch.', 'Ask your Wi-Fi router. It knows everything.', 'My crystal ball needs charging. Try again!', 'The stars are busy watching Netflix.'],
  Serious: ['Consider the facts before deciding.', 'There is not enough information yet.', 'The outcome depends on your next step.', 'Pause and evaluate your options.', 'A careful plan can improve your chances.'],
  Motivational: ['Believe in yourself and take the first step!', 'Your effort can change the outcome.', 'Keep going. Progress takes time.', 'You are more capable than you think!', 'Small steps can lead to big achievements.']
};

let currentView = 'overview';
let chatHistory = [];
let chatBusy = false;
let chatClosed = false;
let toastTimer;

function readStore(key, fallback) {
  try {
    const value = localStorage.getItem(key);
    return value === null ? fallback : JSON.parse(value);
  } catch {
    return fallback;
  }
}
function writeStore(key, value) {
  try { localStorage.setItem(key, JSON.stringify(value)); }
  catch { showToast('Could not save in this browser. Check storage settings.'); }
}
function escapeHtml(value) {
  return String(value ?? '').replace(/[&<>"']/g, ch => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));
}
function showToast(message) {
  const toast = document.getElementById('toast');
  toast.textContent = message;
  toast.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.classList.remove('show'), 2300);
}
function todayISO() {
  const now = new Date();
  const local = new Date(now.getTime() - now.getTimezoneOffset() * 60000);
  return local.toISOString().slice(0, 10);
}
function money(cents) {
  return '₹' + (cents / 100).toLocaleString('en-IN', {minimumFractionDigits: 2, maximumFractionDigits: 2});
}
function pageHeading(title, subtitle, eyebrow = 'ASCENT LABS · PYTHON INTERNSHIP') {
  document.getElementById('pageTitle').textContent = title;
  document.getElementById('pageSubtitle').textContent = subtitle;
  document.getElementById('pageEyebrow').textContent = eyebrow;
  document.getElementById('breadcrumbCurrent').textContent = title;
}

const tasks = [
  {id:'task1', number:'01', title:'Magic 8-Ball', desc:'Ask a question and get a randomly chosen answer from the universe.', icon:'◉'},
  {id:'task2', number:'02', title:'Playlist Organizer', desc:'Add, remove, shuffle and sort your favourite songs.', icon:'♫'},
  {id:'task3', number:'03', title:'Tip & Split Calculator', desc:'Work out the tip and calculate exactly what each person owes.', icon:'₹'},
  {id:'task4', number:'04', title:'Campus Slang Dictionary', desc:'Look up hostel slang and keep adding your own expressions.', icon:'Aa'},
  {id:'task5', number:'05', title:'Digital Diary', desc:'Write dated entries, look back on them and search by keyword.', icon:'▤'},
  {id:'task6', number:'06', title:'Live Weather Check', desc:'Find current weather conditions for cities around the world.', icon:'☼'},
  {id:'task7', number:'07', title:'Password Strength Tool', desc:'Check password strength and generate secure random passwords.', icon:'⌑'},
  {id:'task8', number:'08', title:'AI Chatbot', desc:'Chat with a real AI model and keep conversation history.', icon:'✦', bonus:true}
];

function renderOverview() {
  pageHeading('Build your Python toolkit.', 'Eight practical projects, gathered in one place.');
  const playlist = readStore(STORAGE.playlist, []);
  const slang = readStore(STORAGE.slang, starterSlang);
  const diary = readStore(STORAGE.diary, []);
  document.getElementById('mainContent').innerHTML = `
    <section class="welcome-banner">
      <div><div class="banner-kicker">YOUR INTERNSHIP WORKSPACE</div><h2>Learn by making things that work.</h2><p>Each task is a small, useful tool. Open a project, try the controls and see your work saved in this browser.</p></div>
      <div class="banner-count"><strong>08</strong><small>PROJECTS IN THIS SPACE</small></div>
    </section>
    <section class="stats-grid">
      <div class="stat-card"><div class="stat-top">PROJECTS</div><div class="stat-value">08</div><div class="stat-foot">Tasks 1 to 7 + bonus chatbot</div></div>
      <div class="stat-card"><div class="stat-top">SAVED SONGS</div><div class="stat-value">${playlist.length}</div><div class="stat-foot">Stored in this browser</div></div>
      <div class="stat-card"><div class="stat-top">PERSONAL NOTES</div><div class="stat-value">${diary.length}</div><div class="stat-foot">${Object.keys(slang).length} dictionary terms saved</div></div>
    </section>
    <div class="section-row"><div><h2>Your projects</h2><p>Choose a task to open its workspace.</p></div><span class="mini-tag">01 — 08</span></div>
    <section class="task-grid">${tasks.map(t => `<article class="task-card ${t.bonus?'bonus-card':''}"><div class="task-icon">${t.icon}</div><div class="task-card-body"><div class="task-meta">TASK ${t.number}${t.bonus?' · OPTIONAL BONUS':''}</div><h3>${t.title}</h3><p>${t.desc}</p><button class="card-link" data-view="${t.id}">Open project →</button></div></article>`).join('')}</section>
    <div class="hint-card" style="margin-top:18px"><strong>A quick note about saving</strong><p>Playlist songs, slang entries and diary notes are saved in your browser's local storage. Weather needs internet. The AI chatbot needs your own Gemini API key, which stays on your computer when using the local Python server.</p></div>`;
}

function renderTask1() {
  pageHeading('Magic 8-Ball', 'Ask a question. Pick an answer style. See what comes back.', 'TASK 01 · RANDOM CHOICE');
  document.getElementById('mainContent').innerHTML = `
    <div class="content-grid">
      <section class="panel"><div class="panel-head"><div><h2>Ask the 8-Ball</h2><p>There are no wrong questions. The answer is random each time.</p></div><span class="mini-tag">TASK 01</span></div>
        <form id="magicForm"><div class="field"><label for="magicQuestion">Your question</label><input id="magicQuestion" required maxlength="240" placeholder="Will I finish my project this week?"></div>
        <div class="field"><label for="magicStyle">Answer style</label><select id="magicStyle"><option>Classic</option><option>Funny</option><option>Serious</option><option>Motivational</option></select></div>
        <button class="btn" type="submit">Ask the 8-Ball ↗</button></form>
        <div id="magicAnswer" class="result-box" hidden></div>
      </section>
      <aside class="panel"><div class="panel-head"><div><h2>How it works</h2><p>A small introduction to lists and random choice.</p></div></div><div class="hint-card"><strong>Try a different style</strong><p>The same question can get a different kind of response when you change the category.</p></div><div class="divider"></div><p class="panel-desc">Python idea: <code>random.choice()</code> selects one item from a list. The website uses the browser's random number generator for the same effect.</p></aside>
    </div>`;
}

function renderTask2() {
  pageHeading('Playlist Organizer', 'Keep your music list tidy without losing your favourites.', 'TASK 02 · LISTS & SORTING');
  const songs = readStore(STORAGE.playlist, []);
  document.getElementById('mainContent').innerHTML = `
    <div class="content-grid"><section class="panel"><div class="panel-head"><div><h2>Your playlist</h2><p>${songs.length} ${songs.length===1?'song':'songs'} saved in this browser.</p></div><span class="mini-tag">${songs.length} TRACKS</span></div>
      <form id="songForm" class="form-row"><div class="field" style="margin:0"><label for="songTitle">Add a song</label><input id="songTitle" required maxlength="120" placeholder="Song title"></div><div style="display:flex;align-items:flex-end"><button class="btn" type="submit">Add song +</button></div></form>
      <div class="button-row" style="margin:16px 0"><button class="btn secondary" data-action="shuffle-songs">Shuffle</button><button class="btn secondary" data-action="sort-songs">Sort A–Z</button><button class="btn ghost" data-action="longest-song">Longest title</button></div>
      <div id="playlistResult"></div>
    </section><aside class="panel"><h2>Playlist tools</h2><p class="panel-desc">Your list is saved automatically. It will still be here when you return to this browser.</p><div class="divider"></div><div class="metric-row"><div class="metric"><small>SONGS</small><strong>${songs.length}</strong></div><div class="metric"><small>CHARACTERS</small><strong>${songs.reduce((n,s)=>n+s.length,0)}</strong></div><div class="metric"><small>LONGEST</small><strong>${songs.length?Math.max(...songs.map(s=>s.length)):0}</strong></div></div><div class="hint-card" style="margin-top:14px"><strong>Remember</strong><p>Sort changes the saved order. Shuffle gives the list a new random order.</p></div></aside></div>`;
  renderPlaylistItems();
}
function renderPlaylistItems() {
  const host = document.getElementById('playlistResult');
  if (!host) return;
  const songs = readStore(STORAGE.playlist, []);
  host.innerHTML = songs.length ? `<div class="list">${songs.map((song,index)=>`<div class="list-item"><div><strong>${index+1}. ${escapeHtml(song)}</strong><small>Track ${String(index+1).padStart(2,'0')}</small></div><button class="btn danger small" data-action="remove-song" data-index="${index}">Remove</button></div>`).join('')}</div>` : '<div class="empty-state">Your playlist is empty. Add the first song above.</div>';
}

function renderTask3() {
  pageHeading('Tip & Split Calculator', 'Make the bill easier to settle after dinner with friends.', 'TASK 03 · FUNCTIONS & MONEY');
  document.getElementById('mainContent').innerHTML = `
    <div class="content-grid"><section class="panel"><div class="panel-head"><div><h2>Work out everyone’s share</h2><p>Use an equal split or enter a different bill share for each person.</p></div><span class="mini-tag">INR · ₹</span></div>
      <form id="tipForm"><div class="form-row"><div class="field"><label for="billAmount">Bill amount (₹)</label><input type="number" id="billAmount" min="0.01" step="0.01" value="1200" required></div><div class="field"><label for="tipPercent">Tip percentage</label><input type="number" id="tipPercent" min="0" max="100" step="0.5" value="10" required></div></div>
      <div class="form-row"><div class="field"><label for="peopleCount">Number of people</label><input type="number" id="peopleCount" min="1" max="30" step="1" value="3" required></div><div class="field"><label for="splitMode">Split method</label><select id="splitMode"><option value="equal">Split equally</option><option value="custom">Different share per person</option></select></div></div>
      <div class="field"><label for="personNames">Names (separate with commas)</label><input id="personNames" value="Riya, Aman, Sahil" placeholder="Riya, Aman, Sahil"></div>
      <div class="field" id="customSharesField" hidden><label for="customShares">Each person's bill share, before tip (₹)</label><input id="customShares" placeholder="100, 300, 800"><div class="field-hint">Enter one amount per person. All amounts must add up to the bill.</div></div>
      <button class="btn" type="submit">Calculate each share ↗</button></form><div id="tipResult"></div>
    </section><aside class="panel"><h2>What is included?</h2><p class="panel-desc">The tip is calculated from the full bill, then distributed based on each person's share.</p><div class="hint-card"><strong>Fair rounding</strong><p>Any leftover paise is distributed so that all individual amounts add up exactly to the final total.</p></div><div class="divider"></div><p class="panel-desc">This tool is for splitting a bill. It does not connect to a payment service.</p></aside></div>`;
}

function renderTask4() {
  pageHeading('Campus Slang Dictionary', 'A small dictionary for the phrases you hear around campus and the hostel.', 'TASK 04 · DICTIONARIES');
  const terms = readStore(STORAGE.slang, starterSlang);
  document.getElementById('mainContent').innerHTML = `
    <div class="content-grid"><section class="panel"><div class="panel-head"><div><h2>Look up a term</h2><p>Search is case-insensitive. Add terms as you hear them.</p></div><span class="mini-tag">${Object.keys(terms).length} TERMS</span></div>
      <form id="slangSearchForm"><div class="field"><label for="slangSearch">Search by word</label><input id="slangSearch" placeholder="Try “proxy” or “bunk”"></div><button class="btn secondary" type="submit">Search dictionary</button><button class="btn ghost" type="button" data-action="show-all-slang">Show all</button></form>
      <div id="slangResults" style="margin-top:15px">${renderSlangList(terms)}</div>
    </section><aside class="panel"><h2>Add a campus term</h2><p class="panel-desc">Keep the meaning short and easy to understand.</p>
      <form id="slangAddForm"><div class="field"><label for="newSlangTerm">Term</label><input id="newSlangTerm" required maxlength="60" placeholder="e.g. Scene"></div><div class="field"><label for="newSlangMeaning">Meaning</label><textarea id="newSlangMeaning" required maxlength="500" placeholder="What does it mean on your campus?"></textarea></div><button class="btn" type="submit">Add to dictionary +</button></form>
      <div class="divider"></div><div class="hint-card"><strong>Saved in this browser</strong><p>Your own words remain in the dictionary on this device until browser data is cleared.</p></div>
    </aside></div>`;
}
function renderSlangList(terms, query='') {
  const entries = Object.entries(terms).filter(([term,meaning]) => !query || term.toLowerCase().includes(query.toLowerCase()) || meaning.toLowerCase().includes(query.toLowerCase())).sort((a,b)=>a[0].localeCompare(b[0]));
  if (!entries.length) return '<div class="empty-state">No matching terms. Try another word or add it to the dictionary.</div>';
  return `<div class="list">${entries.map(([term,meaning])=>`<div class="list-item"><div style="min-width:0"><strong>${escapeHtml(term)}</strong><p>${escapeHtml(meaning)}</p></div><div class="list-actions"><button class="btn secondary small" data-action="edit-slang" data-term="${escapeHtml(term)}">Edit</button><button class="btn danger small" data-action="delete-slang" data-term="${escapeHtml(term)}">Delete</button></div></div>`).join('')}</div>`;
}

function renderTask5() {
  pageHeading('Digital Diary', 'Write something down, save it with a date, and find it later.', 'TASK 05 · FILES & DATES');
  const entries = readStore(STORAGE.diary, []);
  document.getElementById('mainContent').innerHTML = `
    <div class="content-grid"><section class="panel"><div class="panel-head"><div><h2>New diary entry</h2><p>Your entries stay in this browser on this device.</p></div><span class="mini-tag">${entries.length} SAVED</span></div>
      <form id="diaryForm"><div class="form-row"><div class="field"><label for="diaryDate">Date</label><input type="date" id="diaryDate" value="${todayISO()}" required></div><div class="field"><label for="diaryTitle">Title</label><input id="diaryTitle" required maxlength="100" placeholder="A little win today"></div></div><div class="field"><label for="diaryBody">Your entry</label><textarea id="diaryBody" required maxlength="5000" placeholder="Write a few lines about your day..."></textarea></div><button class="btn" type="submit">Save diary entry ↗</button></form>
    </section><aside class="panel"><h2>Find an old entry</h2><p class="panel-desc">Search by a word or narrow the list to a date.</p><div class="field"><label for="diarySearch">Keyword search</label><input id="diarySearch" placeholder="e.g. college, project, friends"></div><div class="field"><label for="diaryDateFilter">Date filter</label><input type="date" id="diaryDateFilter"></div><button class="btn secondary" data-action="clear-diary-filter">Clear filters</button><div class="divider"></div><div class="metric-row"><div class="metric"><small>ENTRIES</small><strong>${entries.length}</strong></div><div class="metric"><small>DATES</small><strong>${new Set(entries.map(e=>e.date)).size}</strong></div><div class="metric"><small>WORDS</small><strong>${entries.reduce((n,e)=>n+(e.body.trim()?e.body.trim().split(/\s+/).length:0),0)}</strong></div></div></aside></div>
    <section class="panel" style="margin-top:15px"><div class="panel-head"><div><h2>Your saved entries</h2><p id="diaryListCount">${entries.length} entries, newest first.</p></div><span class="mini-tag">PRIVATE TO THIS BROWSER</span></div><div id="diaryList">${renderDiaryList(entries)}</div></section>`;
}
function renderDiaryList(entries) {
  if (!entries.length) return '<div class="empty-state">No diary entries yet. Add the first one above.</div>';
  const sorted = [...entries].sort((a,b)=>b.date.localeCompare(a.date) || b.id.localeCompare(a.id));
  return `<div class="list">${sorted.map(entry=>`<article class="list-item"><div style="min-width:0;flex:1"><small>${escapeHtml(entry.date)}</small><strong>${escapeHtml(entry.title)}</strong><p>${escapeHtml(entry.body.length>220?entry.body.slice(0,220)+'…':entry.body)}</p></div><div class="list-actions"><button class="btn secondary small" data-action="edit-diary" data-id="${escapeHtml(entry.id)}">Edit</button><button class="btn danger small" data-action="delete-diary" data-id="${escapeHtml(entry.id)}">Delete</button></div></article>`).join('')}</div>`;
}
function updateDiaryFilter() {
  const entries = readStore(STORAGE.diary, []);
  const keyword = (document.getElementById('diarySearch')?.value || '').trim().toLowerCase();
  const dateFilter = document.getElementById('diaryDateFilter')?.value || '';
  const filtered = entries.filter(e => (!dateFilter || e.date===dateFilter) && (!keyword || e.title.toLowerCase().includes(keyword) || e.body.toLowerCase().includes(keyword)));
  const host = document.getElementById('diaryList');
  if (host) host.innerHTML = renderDiaryList(filtered);
  const count = document.getElementById('diaryListCount');
  if (count) count.textContent = `${filtered.length} matching ${filtered.length===1?'entry':'entries'}.`;
}

function renderTask6() {
  pageHeading('Live Weather Check', 'Look up current conditions for one city or compare a few places.', 'TASK 06 · LIVE API');
  document.getElementById('mainContent').innerHTML = `
    <div class="content-grid"><section class="panel"><div class="panel-head"><div><h2>Check the weather</h2><p>Current observations from Open-Meteo. No API key is required.</p></div><span class="mini-tag">LIVE DATA</span></div>
      <form id="weatherForm"><div class="field"><label for="weatherCities">City names</label><input id="weatherCities" required placeholder="Mumbai; Pune; Delhi"><div class="field-hint">Separate multiple cities with a semicolon (;).</div></div><button class="btn" type="submit" id="weatherSubmit">Get current weather ↗</button></form><div id="weatherStatus" class="inline-help">An internet connection is needed to fetch current conditions.</div>
    </section><aside class="panel"><h2>Weather details</h2><p class="panel-desc">Each result includes temperature, feels-like temperature, humidity, wind and the latest reading time.</p><div class="hint-card"><strong>Data source</strong><p>Open-Meteo's public geocoding and forecast APIs. City names are matched to their first search result.</p></div></aside></div>
    <section class="panel" style="margin-top:15px"><div class="panel-head"><div><h2>Weather results</h2><p>Results appear here after a search.</p></div></div><div id="weatherResults" class="empty-state">Enter a city above to begin.</div></section>`;
}
const weatherDescriptions = {0:'Clear sky',1:'Mainly clear',2:'Partly cloudy',3:'Overcast',45:'Fog',48:'Rime fog',51:'Light drizzle',53:'Drizzle',55:'Dense drizzle',56:'Freezing drizzle',57:'Dense freezing drizzle',61:'Slight rain',63:'Moderate rain',65:'Heavy rain',66:'Light freezing rain',67:'Heavy freezing rain',71:'Light snow',73:'Moderate snow',75:'Heavy snow',77:'Snow grains',80:'Rain showers',81:'Moderate rain showers',82:'Heavy rain showers',85:'Snow showers',86:'Heavy snow showers',95:'Thunderstorm',96:'Thunderstorm with hail',99:'Heavy thunderstorm'};
async function fetchCityWeather(city) {
  const geoUrl = new URL('https://geocoding-api.open-meteo.com/v1/search');
  geoUrl.search = new URLSearchParams({name:city,count:'1',language:'en',format:'json'});
  const geoResponse = await fetch(geoUrl);
  if (!geoResponse.ok) throw new Error(`City lookup failed for ${city} (HTTP ${geoResponse.status}).`);
  const geo = await geoResponse.json();
  if (!geo.results?.length) throw new Error(`Could not find “${city}”. Check the spelling.`);
  const place = geo.results[0];
  const weatherUrl = new URL('https://api.open-meteo.com/v1/forecast');
  weatherUrl.search = new URLSearchParams({latitude:place.latitude,longitude:place.longitude,current:'temperature_2m,relative_humidity_2m,apparent_temperature,is_day,precipitation,weather_code,wind_speed_10m',temperature_unit:'celsius',wind_speed_unit:'kmh',timezone:'auto'});
  const weatherResponse = await fetch(weatherUrl);
  if (!weatherResponse.ok) throw new Error(`Weather lookup failed for ${city} (HTTP ${weatherResponse.status}).`);
  const weather = await weatherResponse.json();
  return {place,current:weather.current,timezone:weather.timezone||'local time'};
}

function renderTask7() {
  pageHeading('Password Strength Tool', 'Check a password locally or create a new random one for an account.', 'TASK 07 · STRINGS & SECURITY');
  document.getElementById('mainContent').innerHTML = `
    <div class="content-grid"><section class="panel"><div class="panel-head"><div><h2>Check password strength</h2><p>The password is checked in this page and is not saved.</p></div><span class="mini-tag">LOCAL CHECK</span></div>
      <form id="passwordCheckForm"><div class="field"><label for="passwordToCheck">Password to check</label><input type="password" id="passwordToCheck" autocomplete="off" required placeholder="Enter a password"><div class="field-hint">Avoid using a real password from an important account in a demo.</div></div><button class="btn" type="submit">Check strength</button></form><div id="passwordResult"></div>
    </section><section class="panel"><div class="panel-head"><div><h2>Generate a secure password</h2><p>Choose the length and character types you want.</p></div><span class="mini-tag">RANDOM GENERATOR</span></div>
      <form id="passwordGenerateForm"><div class="field"><label for="passwordLength">Length (8–128 characters)</label><input type="number" id="passwordLength" min="8" max="128" value="18" required></div><div class="form-row"><div><label class="checkline"><input type="checkbox" id="useLower" checked> Lowercase letters</label><label class="checkline"><input type="checkbox" id="useUpper" checked> Uppercase letters</label></div><div><label class="checkline"><input type="checkbox" id="useDigits" checked> Numbers</label><label class="checkline"><input type="checkbox" id="useSymbols" checked> Symbols</label></div></div><label class="checkline" style="margin:12px 0 15px"><input type="checkbox" id="excludeConfusing" checked> Exclude confusing characters (O, 0, I, l, 1)</label><button class="btn" type="submit">Generate password ↗</button></form><div id="generatedPassword"></div>
    </section></div><div class="hint-card" style="margin-top:15px"><strong>Good habit</strong><p>Use a different password for every account and save generated passwords in a reputable password manager. This checker is a learning tool, not a full security audit.</p></div>`;
}
function scorePassword(password) {
  if (!password) return {score:0,label:'Very weak',tips:['Enter a password to check it.']};
  let score=0; const tips=[];
  if(password.length>=16) score+=40; else if(password.length>=12){score+=32;tips.push('Try 16 or more characters for extra protection.');} else if(password.length>=8){score+=22;tips.push('Try a longer password (12–16 characters).');} else {score+=Math.min(15,password.length*2);tips.push('Use at least 8 characters; 12 or more is better.');}
  const checks=[[/[a-z]/.test(password),'Add lowercase letters.'],[ /[A-Z]/.test(password),'Add uppercase letters.'],[/\d/.test(password),'Add numbers.'],[/[^A-Za-z0-9\s]/.test(password),'Add a symbol such as !, # or @.']];
  checks.forEach(([ok,tip])=>{if(ok)score+=15;else tips.push(tip);});
  if(new Set(password).size>=Math.min(10,password.length))score+=10;else tips.push('Avoid repeating the same characters too often.');
  if(['password','123456','qwerty','admin','letmein'].some(x=>password.toLowerCase().includes(x))){score=Math.max(0,score-25);tips.push('Avoid common words and keyboard patterns.');}
  score=Math.min(100,score);
  return {score,label:score>=85?'Strong':score>=65?'Good':score>=40?'Fair':'Weak',tips:tips.length?tips:['Good mix of length and character types. Keep it private.']};
}
function randomIndex(max) { const range = new Uint32Array(1); const limit = Math.floor(0x100000000 / max) * max; let value; do { crypto.getRandomValues(range); value=range[0]; } while(value>=limit); return value%max; }
function secureChoice(text) { return text[randomIndex(text.length)]; }

function renderTask8() {
  pageHeading('Your First AI Bot', 'A command-line chatbot, brought into the website with real AI replies.', 'TASK 08 · OPTIONAL BONUS');
  document.getElementById('mainContent').innerHTML = `
    <div class="notice" id="chatNotice">Checking whether the local AI service is ready…</div>
    <div class="content-grid"><section class="panel"><div class="panel-head"><div><h2>Chat with the bot</h2><p>Messages in this tab are used as context for the next reply.</p></div><button class="btn ghost small" data-action="clear-chat">Clear conversation</button></div>
      <div class="chat-window" id="chatWindow"><div class="chat-bubble bot"><span class="sender">ASCENT BOT</span>Hi! Ask me a question. I’ll use the earlier messages as conversation context.</div></div>
      <form id="chatForm" class="chat-form"><input id="chatInput" maxlength="4000" autocomplete="off" placeholder="Write a message…" required><button class="btn" id="chatSend" type="submit">Send ↗</button></form><div class="inline-help">You can also type <code>/clear</code> to reset the conversation or <code>exit</code> to close this chat panel.</div>
    </section><aside class="panel"><h2>About the AI connection</h2><p class="panel-desc">This page sends the chat history to a small local Python server. The server contacts Google's Gemini API. Your API key is kept on your computer, not in the browser code.</p><div class="hint-card"><strong>Setup required once</strong><p>Add your Gemini API key to the project's local <code>.env</code> file, then start the website using <code>run_website.bat</code>.</p></div><div class="divider"></div><p class="panel-desc">The API provider may apply usage limits or charges. Check your AI Studio account before making requests.</p><p class="panel-desc"><a href="https://aistudio.google.com/app/apikey" target="_blank" rel="noopener">Get a Gemini API key ↗</a></p></aside></div>`;
  renderChatMessages();
  const chatInput = document.getElementById('chatInput');
  const chatSend = document.getElementById('chatSend');
  if (chatClosed && chatInput && chatSend) { chatInput.disabled = true; chatSend.disabled = true; }
  fetch('/api/status').then(r=>r.json()).then(data=>{
    const notice=document.getElementById('chatNotice');
    if(!notice)return;
    if(data.configured){notice.className='hint-card';notice.textContent='Gemini API key detected. The chatbot is ready to use.';}
    else{notice.textContent='AI is not connected yet. Add GEMINI_API_KEY to the project .env file and restart the website. Other seven tasks work without it.';}
  }).catch(()=>{const notice=document.getElementById('chatNotice');if(notice)notice.textContent='The local Python server is not responding. Start the website with run_website.bat.';});
}
function renderChatMessages() {
  const host=document.getElementById('chatWindow');
  if(!host)return;
  if(!chatHistory.length){host.innerHTML='<div class="chat-bubble bot"><span class="sender">ASCENT BOT</span>Hi! Ask me a question. I’ll use the earlier messages as conversation context.</div>';return;}
  host.innerHTML=chatHistory.map(item=>`<div class="chat-bubble ${item.role==='user'?'user':'bot'}"><span class="sender">${item.role==='user'?'YOU':'ASCENT BOT'}</span>${escapeHtml(item.text)}</div>`).join('');
  host.scrollTop=host.scrollHeight;
}

function renderView(view) {
  currentView=view;
  document.querySelectorAll('.nav-item').forEach(btn=>btn.classList.toggle('active',btn.dataset.view===view));
  const views={overview:renderOverview,task1:renderTask1,task2:renderTask2,task3:renderTask3,task4:renderTask4,task5:renderTask5,task6:renderTask6,task7:renderTask7,task8:renderTask8};
  (views[view]||renderOverview)();
  document.getElementById('sidebar').classList.remove('open');
  window.scrollTo({top:0,behavior:'smooth'});
}

function allocateCents(totalCents, weights) {
  if(!weights.length) throw new Error('At least one person is required.');
  const clean=weights.map(w=>Math.max(0,Number(w)));
  const sum=clean.reduce((a,b)=>a+b,0);
  if(sum<=0) throw new Error('The shares must add up to more than zero.');
  const exact=clean.map(w=>totalCents*w/sum);
  const result=exact.map(Math.floor);
  let remaining=totalCents-result.reduce((a,b)=>a+b,0);
  const order=exact.map((v,i)=>({i,rem:v-Math.floor(v)})).sort((a,b)=>b.rem-a.rem);
  for(let i=0;i<remaining;i++)result[order[i%order.length].i]++;
  return result;
}

async function handleSubmit(event) {
  const form=event.target;
  if(!form.id)return;
  event.preventDefault();
  if(form.id==='magicForm'){
    const q=document.getElementById('magicQuestion').value.trim();
    const style=document.getElementById('magicStyle').value;
    const answers=magicAnswers[style];
    const answer=answers[randomIndex(answers.length)];
    const host=document.getElementById('magicAnswer');
    host.hidden=false;host.innerHTML=`<h3>The 8-Ball says…</h3><p><strong>${escapeHtml(answer)}</strong></p><div class="inline-help">Question: ${escapeHtml(q)} · ${escapeHtml(style)} style</div>`;
  }
  if(form.id==='songForm'){
    const title=document.getElementById('songTitle').value.trim();
    if(!title)return;
    const songs=readStore(STORAGE.playlist,[]);songs.push(title);writeStore(STORAGE.playlist,songs);renderTask2();showToast('Song added to your playlist.');
  }
  if(form.id==='tipForm'){
    try{
      const bill=Number(document.getElementById('billAmount').value);const pct=Number(document.getElementById('tipPercent').value);const people=Number(document.getElementById('peopleCount').value);const mode=document.getElementById('splitMode').value;
      if(!Number.isFinite(bill)||bill<=0||!Number.isFinite(pct)||pct<0||pct>100||!Number.isInteger(people)||people<1||people>30)throw new Error('Enter a valid bill, tip percentage and number of people.');
      const billCents=Math.round(bill*100);const tipCents=Math.round(billCents*pct/100);const namesRaw=document.getElementById('personNames').value.split(',').map(x=>x.trim());const names=Array.from({length:people},(_,i)=>namesRaw[i]||`Person ${i+1}`);
      let billShares;
      if(mode==='equal')billShares=allocateCents(billCents,Array(people).fill(1));
      else{const raw=document.getElementById('customShares').value.split(',').map(x=>x.trim());if(raw.length!==people||raw.some(x=>x===''||!Number.isFinite(Number(x))||Number(x)<0))throw new Error('Enter one non-negative share per person, separated by commas.');billShares=raw.map(x=>Math.round(Number(x)*100));if(billShares.reduce((a,b)=>a+b,0)!==billCents)throw new Error(`The custom shares must add up to ${money(billCents)}.`);}
      const tipShares=allocateCents(tipCents,billShares);const final=billShares.map((c,i)=>c+tipShares[i]);
      const rows=names.map((name,i)=>`<div class="list-item"><div><strong>${escapeHtml(name)}</strong><small>Bill ${money(billShares[i])} · Tip ${money(tipShares[i])}</small></div><strong>${money(final[i])}</strong></div>`).join('');
      document.getElementById('tipResult').innerHTML=`<div class="result-box"><h3>Everyone’s share</h3><div class="list">${rows}</div><div class="metric-row"><div class="metric"><small>BILL</small><strong>${money(billCents)}</strong></div><div class="metric"><small>TIP (${pct}%)</small><strong>${money(tipCents)}</strong></div><div class="metric"><small>TOTAL</small><strong>${money(billCents+tipCents)}</strong></div></div></div>`;
    }catch(error){document.getElementById('tipResult').innerHTML=`<div class="notice">${escapeHtml(error.message)}</div>`;}
  }
  if(form.id==='slangSearchForm'){
    const query=document.getElementById('slangSearch').value.trim();const terms=readStore(STORAGE.slang,starterSlang);document.getElementById('slangResults').innerHTML=renderSlangList(terms,query);
  }
  if(form.id==='slangAddForm'){
    const term=document.getElementById('newSlangTerm').value.trim();const meaning=document.getElementById('newSlangMeaning').value.trim();const terms=readStore(STORAGE.slang,starterSlang);const existing=Object.keys(terms).find(k=>k.toLowerCase()===term.toLowerCase());
    if(existing){showToast('That term already exists. Edit its meaning instead.');return;}
    terms[term]=meaning;writeStore(STORAGE.slang,terms);renderTask4();showToast('New term added.');
  }
  if(form.id==='diaryForm'){
    const entry={id:`${Date.now()}-${Math.random().toString(16).slice(2,7)}`,date:document.getElementById('diaryDate').value,title:document.getElementById('diaryTitle').value.trim(),body:document.getElementById('diaryBody').value.trim()};
    if(!entry.date||!entry.title||!entry.body){showToast('Complete the date, title and entry first.');return;}
    const entries=readStore(STORAGE.diary,[]);entries.push(entry);writeStore(STORAGE.diary,entries);renderTask5();showToast('Diary entry saved.');
  }
  if(form.id==='weatherForm'){
    const cities=document.getElementById('weatherCities').value.split(';').map(x=>x.trim()).filter(Boolean);
    const status=document.getElementById('weatherStatus');const results=document.getElementById('weatherResults');const button=document.getElementById('weatherSubmit');
    if(!cities.length)return;
    status.textContent='Looking up cities and fetching current conditions…';button.disabled=true;results.className='empty-state';results.textContent='Loading weather data…';
    const found=[];const errors=[];
    for(const city of cities.slice(0,6)){try{found.push(await fetchCityWeather(city));}catch(error){errors.push(error.message);}}
    button.disabled=false;status.textContent=`${found.length} ${found.length===1?'city':'cities'} found · Updated from Open-Meteo`;
    if(!found.length){results.className='notice';results.innerHTML=errors.map(escapeHtml).join('<br>');return;}
    results.className='weather-cards';results.innerHTML=found.map(item=>{const c=item.current,p=item.place;const location=[p.name,p.admin1,p.country].filter(Boolean).join(', ');return `<article class="weather-card"><div class="city">${escapeHtml(location)}</div><div class="temp">${c.temperature_2m??'—'}°C</div><div class="condition">${escapeHtml(weatherDescriptions[c.weather_code]||'Conditions unavailable')}</div><div class="weather-meta"><span>Feels ${c.apparent_temperature??'—'}°</span><span>${c.relative_humidity_2m??'—'}% RH</span></div><div class="weather-meta"><span>Wind</span><strong>${c.wind_speed_10m??'—'} km/h</strong></div><div class="inline-help">${escapeHtml(String(c.time||'Time not available'))} · ${escapeHtml(item.timezone)}</div></article>`;}).join('')+(errors.length?`<div class="notice" style="grid-column:1/-1">${errors.map(escapeHtml).join('<br>')}</div>`:'');
  }
  if(form.id==='passwordCheckForm'){
    const password=document.getElementById('passwordToCheck').value;const result=scorePassword(password);const host=document.getElementById('passwordResult');host.innerHTML=`<div class="result-box"><div style="display:flex;justify-content:space-between;gap:10px"><h3>${result.label}</h3><strong>${result.score}/100</strong></div><div class="bar-track"><div class="bar-fill" style="width:${result.score}%"></div></div><div class="inline-help">${result.tips.map(escapeHtml).join('<br>')}</div></div>`;
  }
  if(form.id==='passwordGenerateForm'){
    const length=Number(document.getElementById('passwordLength').value);const choices=[];let lower='abcdefghijklmnopqrstuvwxyz',upper='ABCDEFGHIJKLMNOPQRSTUVWXYZ',digits='0123456789',symbols='!@#$%^&*()-_=+[]{}:;,.?/';
    const exclude=document.getElementById('excludeConfusing').checked;const confusing='O0oIl1|`\'"';if(exclude){lower=[...lower].filter(c=>!confusing.includes(c)).join('');upper=[...upper].filter(c=>!confusing.includes(c)).join('');digits=[...digits].filter(c=>!confusing.includes(c)).join('');symbols=[...symbols].filter(c=>!confusing.includes(c)).join('');}
    if(document.getElementById('useLower').checked)choices.push(lower);if(document.getElementById('useUpper').checked)choices.push(upper);if(document.getElementById('useDigits').checked)choices.push(digits);if(document.getElementById('useSymbols').checked)choices.push(symbols);
    const host=document.getElementById('generatedPassword');
    if(!Number.isInteger(length)||length<8||length>128||!choices.length||length<choices.length){host.innerHTML='<div class="notice">Choose a length from 8 to 128 and at least one character type. The length must fit all selected types.</div>';return;}
    try{const all=choices.join('');const chars=choices.map(secureChoice);while(chars.length<length)chars.push(secureChoice(all));for(let i=chars.length-1;i>0;i--){const j=randomIndex(i+1);[chars[i],chars[j]]=[chars[j],chars[i]];}const password=chars.join('');const rating=scorePassword(password);host.innerHTML=`<div class="result-box"><div class="code-label">YOUR GENERATED PASSWORD</div><div style="font:500 16px 'DM Mono';overflow-wrap:anywhere;color:#d9edff" id="generatedValue">${escapeHtml(password)}</div><div class="button-row" style="margin-top:11px"><button class="btn secondary small" type="button" data-action="copy-generated">Copy password</button><span class="pill">${rating.label} · ${rating.score}/100</span></div></div>`;}catch(error){host.innerHTML=`<div class="notice">${escapeHtml(error.message)}</div>`;}
  }
  if(form.id==='chatForm'){
    const input=document.getElementById('chatInput');const text=input.value.trim();if(!text||chatBusy||chatClosed)return;input.value='';
    if(text.toLowerCase()==='/clear'){chatHistory=[];chatClosed=false;renderChatMessages();showToast('Conversation cleared.');return;}
    if(['exit','quit'].includes(text.toLowerCase())){chatHistory.push({role:'user',text});chatHistory.push({role:'model',text:'See you next time! This chat session has ended. Use Clear conversation to start again.'});chatClosed=true;renderChatMessages();input.disabled=true;document.getElementById('chatSend').disabled=true;return;}
    chatHistory.push({role:'user',text});renderChatMessages();chatBusy=true;document.getElementById('chatSend').disabled=true;
    const wait={role:'model',text:'Thinking…'};chatHistory.push(wait);renderChatMessages();
    try{const history=chatHistory.slice(0,-1);const response=await fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({history})});const data=await response.json();if(!response.ok)throw new Error(data.error||'The AI request failed.');chatHistory.pop();chatHistory.push({role:'model',text:data.reply});if(chatHistory.length>22)chatHistory=chatHistory.slice(-22);}
    catch(error){chatHistory.pop();chatHistory.push({role:'model',text:`I couldn't get a reply: ${error.message}`});}
    finally{chatBusy=false;const send=document.getElementById('chatSend');if(send)send.disabled=false;renderChatMessages();}
  }
}

function handleClick(event) {
  const viewButton=event.target.closest('[data-view]');
  if(viewButton){event.preventDefault();renderView(viewButton.dataset.view);return;}
  const actionButton=event.target.closest('[data-action]');
  if(!actionButton)return;
  const action=actionButton.dataset.action;
  if(action==='shuffle-songs'){
    const songs=readStore(STORAGE.playlist,[]);for(let i=songs.length-1;i>0;i--){const j=randomIndex(i+1);[songs[i],songs[j]]=[songs[j],songs[i]];}writeStore(STORAGE.playlist,songs);renderPlaylistItems();showToast('Playlist shuffled.');
  }
  if(action==='sort-songs'){const songs=readStore(STORAGE.playlist,[]).sort((a,b)=>a.localeCompare(b,undefined,{sensitivity:'base'}));writeStore(STORAGE.playlist,songs);renderPlaylistItems();showToast('Playlist sorted A–Z.');}
  if(action==='remove-song'){const songs=readStore(STORAGE.playlist,[]);const index=Number(actionButton.dataset.index);if(index>=0&&index<songs.length){const removed=songs.splice(index,1)[0];writeStore(STORAGE.playlist,songs);renderPlaylistItems();showToast(`Removed ${removed}.`);}}
  if(action==='longest-song'){const songs=readStore(STORAGE.playlist,[]);const host=document.getElementById('playlistResult');if(!songs.length){showToast('Add a song first.');return;}const max=Math.max(...songs.map(s=>s.length));const longest=songs.filter(s=>s.length===max);const box=document.createElement('div');box.className='result-box';box.innerHTML=`<h3>Longest song title${longest.length>1?'s':''}</h3><p>${longest.map(escapeHtml).join('<br>')} · ${max} characters</p>`;host.prepend(box);}
  if(action==='show-all-slang'){document.getElementById('slangResults').innerHTML=renderSlangList(readStore(STORAGE.slang,starterSlang));document.getElementById('slangSearch').value='';}
  if(action==='edit-slang'){const term=actionButton.dataset.term;const terms=readStore(STORAGE.slang,starterSlang);const replacement=prompt(`Edit the meaning of “${term}”:`,terms[term]);if(replacement===null)return;if(!replacement.trim()){showToast('Meaning cannot be empty.');return;}terms[term]=replacement.trim();writeStore(STORAGE.slang,terms);document.getElementById('slangResults').innerHTML=renderSlangList(terms,document.getElementById('slangSearch').value.trim());showToast('Meaning updated.');}
  if(action==='delete-slang'){const term=actionButton.dataset.term;if(!confirm(`Delete “${term}” from the dictionary?`))return;const terms=readStore(STORAGE.slang,starterSlang);delete terms[term];writeStore(STORAGE.slang,terms);document.getElementById('slangResults').innerHTML=renderSlangList(terms,document.getElementById('slangSearch').value.trim());showToast('Term deleted.');}
  if(action==='clear-diary-filter'){document.getElementById('diarySearch').value='';document.getElementById('diaryDateFilter').value='';updateDiaryFilter();}
  if(action==='edit-diary'){const id=actionButton.dataset.id;const entries=readStore(STORAGE.diary,[]);const entry=entries.find(e=>e.id===id);if(!entry)return;const title=prompt('Edit the entry title:',entry.title);if(title===null)return;if(!title.trim()){showToast('Title cannot be empty.');return;}const body=prompt('Edit the entry text:',entry.body);if(body===null)return;if(!body.trim()){showToast('Entry text cannot be empty.');return;}entry.title=title.trim();entry.body=body.trim();writeStore(STORAGE.diary,entries);updateDiaryFilter();showToast('Diary entry updated.');}
  if(action==='delete-diary'){const id=actionButton.dataset.id;const entries=readStore(STORAGE.diary,[]);const entry=entries.find(e=>e.id===id);if(!entry||!confirm(`Delete “${entry.title}”?`))return;writeStore(STORAGE.diary,entries.filter(e=>e.id!==id));updateDiaryFilter();showToast('Diary entry deleted.');}
  if(action==='clear-chat'){chatHistory=[];chatClosed=false;renderChatMessages();const input=document.getElementById('chatInput');const send=document.getElementById('chatSend');if(input)input.disabled=false;if(send)send.disabled=false;showToast('Conversation cleared.');}
  if(action==='copy-generated'){const value=document.getElementById('generatedValue')?.textContent||'';if(!value)return;navigator.clipboard?.writeText(value).then(()=>showToast('Password copied.')).catch(()=>showToast('Clipboard access was blocked by the browser.'));}
}

document.addEventListener('submit', handleSubmit);
document.addEventListener('click', handleClick);
document.addEventListener('input', event=>{if(event.target.id==='diarySearch')updateDiaryFilter();});
document.addEventListener('change', event=>{if(event.target.id==='diaryDateFilter')updateDiaryFilter();if(event.target.id==='splitMode'){const field=document.getElementById('customSharesField');if(field)field.hidden=event.target.value!=='custom';}});
document.getElementById('mobileMenu').addEventListener('click',()=>document.getElementById('sidebar').classList.toggle('open'));
renderView('overview');
