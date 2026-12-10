from flask import Flask, render_template_string, send_from_directory
import os

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.route('/gech.jpg')
def gech_image():
    return send_from_directory(BASE_DIR, 'gech.jpg')

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Gech Car Ekub | ጌች የመኪና እቁብ</title>
<style>
  * { box-sizing: border-box; font-family: system-ui, -apple-system, sans-serif; }
  body { margin: 0; min-height: 100vh; background: #09090b; color: #fff; }
  .top-hero {
    position: relative; height: 35vh; min-height: 235px;
    background: url('/gech.jpg') top center/cover no-repeat;
    display: flex; flex-direction: column; justify-content: space-between; padding: 10px 12px;
  }
  .top-hero::after {
    content: ""; position: absolute; left: 0; right: 0; bottom: 0; height: 50px;
    background: linear-gradient(to bottom, transparent, #09090b); pointer-events: none;
  }
  .top-controls {
    display: flex; gap: 5px; z-index: 2; background: rgba(0, 0, 0, 0.55);
    backdrop-filter: blur(6px); padding: 5px; border-radius: 12px; border: 1px solid rgba(255,255,255,0.25);
  }
  .lang-btn {
    flex: 1; padding: 6px 3px; border: none; border-radius: 8px;
    background: rgba(255, 255, 255, 0.88); color: #111; font-weight: 800; cursor: pointer; font-size: 0.76rem;
  }
  .lang-btn.active { background: #d90429; color: #fff; }
  .admin-toggle {
    background: #111; color: #fff; border: 1px solid #d90429;
    padding: 6px 9px; border-radius: 8px; font-weight: 800; font-size: 0.76rem; cursor: pointer;
  }
  .host-badge {
    z-index: 2; align-self: flex-start; background: rgba(0, 0, 0, 0.72);
    border-left: 3px solid #d90429; padding: 4px 10px; border-radius: 6px; font-size: 0.78rem; font-weight: 700;
  }
  .car-canvas {
    min-height: 65vh; background-color: #09090b; background-position: center;
    background-size: cover; background-repeat: no-repeat; padding: 10px 12px 30px; transition: 0.3s;
  }
  .floating-card {
    background: rgba(255, 255, 255, 0.50); backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px);
    color: #000; border-radius: 18px; padding: 14px; margin-bottom: 12px;
    box-shadow: 0 8px 24px rgba(0,0,0,0.5); border: 1px solid rgba(255, 255, 255, 0.65); border-top: 4px solid #d90429;
  }
  .dark-card {
    background: rgba(15, 15, 18, 0.92); color: #fff;
    border: 1px solid rgba(255,255,255,0.2); border-top: 4px solid #d90429;
  }
  .title { text-align: center; margin: 0 0 8px; font-size: 1.15rem; font-weight: 900; color: #111; }
  .price-row {
    display: flex; justify-content: space-between; align-items: center; gap: 6px;
    background: rgba(255,255,255,0.9); padding: 6px 10px; border-radius: 12px; margin-bottom: 8px;
  }
  .price-tag { font-size: 0.82rem; font-weight: 900; color: #d90429; }
  .choose-car-btn {
    background: #111; color: #fff; border: 1.5px solid #d90429; padding: 6px 10px;
    border-radius: 9px; font-weight: 800; font-size: 0.78rem; cursor: pointer;
  }
  .legend {
    display: flex; justify-content: space-around; font-size: 0.78rem; font-weight: 800;
    background: rgba(255,255,255,0.88); padding: 6px; border-radius: 10px;
  }
  .grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 8px; }
  .num {
    padding: 12px 0; text-align: center; border-radius: 11px; font-weight: 900;
    color: #fff; cursor: pointer; font-size: 0.95rem; box-shadow: 0 3px 8px rgba(0,0,0,0.35);
  }
  .free { background: rgba(22, 163, 74, 0.92); }
  .pending { background: rgba(234, 179, 8, 0.94); color: #111; cursor: not-allowed; }
  .taken { background: rgba(220, 38, 38, 0.92); cursor: not-allowed; }
  .pager { display: flex; justify-content: space-between; align-items: center; margin-top: 12px; gap: 10px; }
  .page-btn { padding: 9px 14px; border: none; border-radius: 10px; background: #111; color: #fff; font-weight: 800; font-size: 0.82rem; cursor: pointer; }
  .page-btn:disabled { opacity: 0.35; cursor: not-allowed; }
  .page-info { font-weight: 900; font-size: 0.85rem; background: rgba(255,255,255,0.88); padding: 6px 12px; border-radius: 8px; color: #111; }
  .trust-footer {
    background: rgba(15, 15, 18, 0.92); backdrop-filter: blur(8px); color: #fff;
    border-radius: 16px; padding: 14px; margin-top: 14px;
    border: 1px solid rgba(234, 179, 8, 0.45); border-top: 3px solid #eab308;
    text-align: center; box-shadow: 0 8px 22px rgba(0,0,0,0.55);
  }
  .trust-title { color: #eab308; font-weight: 900; font-size: 0.92rem; margin-bottom: 4px; }
  .trust-sub { color: #d4d4d8; font-size: 0.78rem; line-height: 1.45; margin-bottom: 8px; }
  .trust-phone {
    display: inline-block; background: #18181b; border: 1px solid #d90429;
    color: #fff; padding: 5px 12px; border-radius: 20px; font-weight: 800; font-size: 0.8rem;
  }
  .modal-bg { display: none; position: fixed; inset: 0; background: rgba(0,0,0,0.82); z-index: 50; align-items: center; justify-content: center; padding: 14px; }
  .modal-box { background: #fff; color: #111; width: 100%; max-width: 410px; border-radius: 18px; padding: 16px; border-top: 5px solid #d90429; max-height: 90vh; overflow-y: auto; }
  input { width: 100%; padding: 9px; margin: 4px 0 10px; border-radius: 9px; border: 1.5px solid #ccc; font-size: 0.9rem; }
  .btn-red { width: 100%; padding: 11px; background: #d90429; color: #fff; border: none; border-radius: 10px; font-weight: 800; cursor: pointer; margin-top: 4px; }
  .btn-black { width: 100%; padding: 10px; background: #111; color: #fff; border: none; border-radius: 10px; font-weight: 800; margin-top: 6px; cursor: pointer; }
  .admin-menu-btn { width: 100%; padding: 14px; background: #18181b; color: #fff; border: 1.5px solid #d90429; border-radius: 12px; font-weight: 800; font-size: 0.95rem; margin-bottom: 10px; text-align: left; cursor: pointer; }
  .car-select-card { display: flex; align-items: center; gap: 10px; border: 2px solid #e4e4e7; border-radius: 12px; padding: 8px; margin-bottom: 10px; cursor: pointer; }
  .car-select-card.selected { border-color: #d90429; background: #fff1f2; }
  .car-thumb { width: 75px; height: 55px; border-radius: 8px; object-fit: cover; background: #27272a; }
  .hidden { display: none !important; }
  .pending-item { background: #222; padding: 10px; border-radius: 10px; margin-bottom: 8px; border-left: 4px solid #eab308; font-size: 0.84rem; }
  .buyer-row { background: #1f1f23; padding: 8px; border-radius: 8px; margin-bottom: 6px; border-left: 3px solid #16a34a; font-size: 0.84rem; }
  .row-btns { display: flex; gap: 6px; margin-top: 8px; }
  .btn-approve { flex: 1; background: #16a34a; color: #fff; border: none; padding: 7px; border-radius: 7px; font-weight: 800; }
  .btn-reject { flex: 1; background: #dc2626; color: #fff; border: none; padding: 7px; border-radius: 7px; font-weight: 800; }
</style>
</head>
<body>
  <div class="top-hero">
    <div class="top-controls">
      <button class="lang-btn active" onclick="setLang('am', this)">አማርኛ</button>
      <button class="lang-btn" onclick="setLang('en', this)">English</button>
      <button class="lang-btn" onclick="setLang('om', this)">Afaan Oromoo</button>
      <button class="admin-toggle" onclick="openAdminGate()">Admin</button>
    </div>
    <div class="host-badge" id="activeCarBadge">★ ጌች የመኪና እቁብ • Car 1</div>
  </div>

  <div class="car-canvas" id="carCanvas">
    <div id="userView">
      <div class="floating-card">
        <div class="title" id="appTitle">ጌች የመኪና እቁብ | Gech Car Ekub</div>
        <div class="price-row">
          <span class="price-tag" id="priceDisplay">የቲኬት ዋጋ: 7,500 ETB</span>
          <button class="choose-car-btn" id="btnChooseCar" onclick="openCarSelector()">🚗 መኪና ምረጥ</button>
        </div>
        <div class="legend">
          <span style="color:#15803d">● <span id="lblFree">ክፍት</span></span>
          <span style="color:#a16207">● <span id="lblPend">በሂደት ላይ</span></span>
          <span style="color:#b91c1c">● <span id="lblTaken">የተያዘ</span></span>
        </div>
      </div>

      <div class="floating-card">
        <div class="grid" id="board"></div>
        <div class="pager">
          <button class="page-btn" id="btnBack" onclick="changePage(-1)">⬅ ተመለስ</button>
          <span class="page-info" id="pageIndicator">1 / 2</span>
          <button class="page-btn" id="btnNext" onclick="changePage(1)">ቀጣይ ➡</button>
        </div>
      </div>

      <div class="trust-footer">
        <div class="trust-title" id="footTitle">🇪🇹 ጌች የመኪና እቁብ • ታማኝ እና ግልጽ አሰራር</div>
        <div class="trust-sub" id="footSub">በጌታቸው ፍቃዱ (ጌች) የሚመራ • ዕጣው በህዝብ ፊት በቀጥታ ይወጣል</div>
        <div class="trust-phone" id="footPhone">📞 ድጋፍ / Support: 0924242419 / 0949503030</div>
      </div>
    </div>

    <div id="adminView" class="hidden">
      <div class="floating-card dark-card">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
          <strong style="font-size:1.05rem;" id="admHeaderTitle">⚙️ የአስተዳዳሪ ገጽ (Admin)</strong>
          <button onclick="exitAdmin()" id="btnExitAdm" style="background:#d90429; color:#fff; border:none; padding:5px 10px; border-radius:8px; font-weight:800;">ውጣ / Exit</button>
        </div>

        <div id="adminMainMenu">
          <button class="admin-menu-btn" onclick="showAdminSub('secCars')" id="menuBtnCars">1. 🚗 የሚሸጡ መኪኖች (Cars to Sell)</button>
          <button class="admin-menu-btn" onclick="showAdminSub('secSold')" id="menuBtnSold">2. 🎟 የተሸጡ ቲኬቶች (Tickets Sold)</button>
          <button class="admin-menu-btn" onclick="showAdminSub('secSettings')" id="menuBtnSettings">3. 🔒 ቅንብሮች (Settings)</button>
        </div>
        <div id="secCars" class="hidden">
          <h4 style="margin:0 0 8px; color:#d90429;" id="subCarsTitle">የሚሸጡ መኪኖች (Cars to Sell)</h4>
          <div style="background:#1c1c21; padding:10px; border-radius:12px; margin-bottom:10px; border:1px solid #333;">
            <strong id="lblCar1Head">መኪና 1 (Car 1)</strong>
            <input type="text" id="c1Name" placeholder="Car 1 Name & Model">
            <input type="file" accept="image/*" onchange="uploadCarImg(1, event)" style="background:#fff; color:#111;">
            <div style="display:flex; gap:6px;">
              <input type="number" id="c1Price" placeholder="Ticket Price">
              <input type="number" id="c1Total" placeholder="Total Tickets">
            </div>
          </div>
          <div style="background:#1c1c21; padding:10px; border-radius:12px; margin-bottom:10px; border:1px solid #333;">
            <strong id="lblCar2Head">መኪና 2 (Car 2)</strong>
            <input type="text" id="c2Name" placeholder="Car 2 Name & Model">
            <input type="file" accept="image/*" onchange="uploadCarImg(2, event)" style="background:#fff; color:#111;">
            <div style="display:flex; gap:6px;">
              <input type="number" id="c2Price" placeholder="Ticket Price">
              <input type="number" id="c2Total" placeholder="Total Tickets">
            </div>
          </div>
          <button class="btn-red" onclick="saveCarsConfig()" id="btnSaveCars">መረጃውን አስቀምጥ / Save Cars</button>
          <button class="btn-black" onclick="backToAdminMenu()" id="btnBackAdm1">⬅ ተመለስ / Back</button>
        </div>

        <div id="secSold" class="hidden">
          <h4 style="margin:0 0 8px; color:#d90429;" id="subSoldTitle">የተሸጡ ቲኬቶች (Tickets Sold)</h4>
          <div style="display:flex; gap:6px; margin-bottom:10px;">
            <button class="btn-red" style="margin:0;" onclick="renderSoldForCar(1)" id="tabSoldC1">መኪና 1 (Car 1)</button>
            <button class="btn-black" style="margin:0; border:1px solid #d90429;" onclick="renderSoldForCar(2)" id="tabSoldC2">መኪና 2 (Car 2)</button>
          </div>
          <div style="font-size:0.85rem; color:#eab308; font-weight:800; margin-bottom:4px;" id="lblPendHead">በሂደት ላይ ያሉ (Pending):</div>
          <div id="pendingList"></div>
          <div style="font-size:0.85rem; color:#22c55e; font-weight:800; margin:10px 0 4px;" id="lblBuyersHead">የገዙ ሰዎች ዝርዝር (Buyers):</div>
          <div id="buyersList"></div>
          <button class="btn-black" onclick="backToAdminMenu()" id="btnBackAdm2">⬅ ተመለስ / Back</button>
        </div>

        <div id="secSettings" class="hidden">
          <h4 style="margin:0 0 8px; color:#d90429;" id="subSetTitle">ቅንብሮች (Settings)</h4>
          <label style="font-size:0.85rem;" id="lblNewPass">የይለፍ ቃል ቀይር (Change Admin Password):</label>
          <input type="password" id="newPassInput" placeholder="New Password">
          <button class="btn-red" onclick="changePassword()" id="btnSavePass">የይለፍ ቃል አስቀምጥ / Save Password</button>
          <button class="btn-black" style="border:1px solid #38bdf8; margin-top:10px;" onclick="postToTelegram()" id="btnTgPost">✈️ ወደ ቴሌግራም ግሩፕ ላክ / Post to TG</button>
          <button class="btn-black" onclick="backToAdminMenu()" id="btnBackAdm3">⬅ ተመለስ / Back</button>
        </div>
      </div>
    </div>
  </div>

  <div class="modal-bg" id="carSelectModal">
    <div class="modal-box">
      <h3 style="margin-top:0; color:#d90429;" id="selectCarModalTitle">🚗 መኪና ይምረጡ (Choose Car)</h3>
      <div id="carOptionsContainer"></div>
      <button class="btn-black" onclick="document.getElementById('carSelectModal').style.display='none'" id="btnCloseCarModal">ዝጋ / Close</button>
    </div>
  </div>

  <div class="modal-bg" id="bookingModal">
    <div class="modal-box">
      <h3 id="modalTitle" style="margin-top:0; color:#d90429;">ቁጥር #01 ይያዙ</h3>
      <div id="stepDetails">
        <label id="lblName" style="font-weight:700; font-size:0.85rem;">ሙሉ ስም:</label>
        <input type="text" id="buyerName" placeholder="Full Name">
        <label id="lblPhone" style="font-weight:700; font-size:0.85rem;">ስልክ ቁጥር:</label>
        <input type="tel" id="buyerPhone" placeholder="09...">
        <button class="btn-red" id="btnToPay" onclick="goToPayment()">ወደ ክፍያ ይቀጥሉ ➡</button>
      </div>
      <div id="stepPayment" class="hidden">
        <div style="background:#f4f4f5; padding:10px; border-radius:10px; font-size:0.85rem; border-left:4px solid #d90429; margin-bottom:10px;">
          <strong>Gech Official Accounts:</strong><br>
          • CBE: <strong>1000705305483</strong> (Getachew Fikadu)<br>
          • Telebirr: <strong>0924242419</strong><br>
          • Amount: <strong id="payAmountText">7,500 ETB</strong>
        </div>
        <label id="lblProof" style="font-weight:700; font-size:0.85rem;">የክፍያ ደረሰኝ (Screenshot) ያስገቡ:</label>
        <input type="file" id="proofFile" accept="image/*">
        <button class="btn-red" id="btnSubmitPay" onclick="submitBooking()">ክፍያውን ያረጋግጡ ✔</button>
      </div>
      <button class="btn-black" id="btnCancel" onclick="closeModal()">ዝጋ</button>
    </div>
  </div>

  <div class="modal-bg" id="loginModal">
    <div class="modal-box">
      <h3 style="margin-top:0;">🔒 Admin Login</h3>
      <p style="font-size:0.82rem; color:#555;">Default Password: <b>1234</b></p>
      <input type="password" id="adminPassInput" placeholder="Password">
      <button class="btn-red" onclick="verifyAdmin()">Login</button>
      <button class="btn-black" onclick="document.getElementById('loginModal').style.display='none'">Cancel</button>
    </div>
  </div>
<script>
  let curLang = 'am';
  let adminPassword = localStorage.getItem('gech_admin_pass') || '1234';
  let activeCarId = 1;
  let adminSoldCarId = 1;
  let currentPage = 1;
  const perPage = 30;
  let selectedNum = null;

  let cars = {
    1: {
      name: "Car 1 - BYD Yuan Up (2025)",
      photo: "",
      price: 7500,
      total: 60,
      tickets: {
        7: { status: 'taken', name: 'Hana Girma', phone: '0911456789' },
        5: { status: 'pending', name: 'Mulugeta T.', phone: '0913554433', proofImg: '' }
      }
    },
    2: {
      name: "Car 2 - Toyota Vitz (2022)",
      photo: "",
      price: 5000,
      total: 45,
      tickets: {
        3: { status: 'taken', name: 'Dawit Bekele', phone: '0912987654' }
      }
    }
  };

  const i18n = {
    am: {
      title: "ጌች የመኪና እቁብ | Gech Car Ekub", free: "ክፍት", pend: "በሂደት ላይ", taken: "የተያዘ",
      back: "⬅ ተመለስ", next: "ቀጣይ ➡", price: "የቲኬት ዋጋ: ", chooseCar: "🚗 መኪና ምረጥ",
      bookTitle: "ቁጥር #", name: "ሙሉ ስም:", phone: "ስልክ ቁጥር:", toPay: "ወደ ክፍያ ይቀጥሉ ➡",
      proof: "የክፍያ ደረሰኝ (Screenshot) ያስገቡ:", submit: "ክፍያውን ያረጋግጡ ✔", cancel: "ዝጋ",
      admTitle: "⚙️ የአስተዳዳሪ ገጽ", exit: "ውጣ",
      mCars: "1. 🚗 የሚሸጡ መኪኖች", mSold: "2. 🎟 የተሸጡ ቲኬቶች", mSet: "3. 🔒 ቅንብሮች",
      c1Head: "መኪና 1 (Car 1)", c2Head: "መኪና 2 (Car 2)", saveCars: "መረጃውን አስቀምጥ ✔",
      pendHead: "በሂደት ላይ ያሉ (Pending):", buyersHead: "የገዙ ሰዎች ዝርዝር (Buyers):",
      newPass: "አዲስ የይለፍ ቃል:", savePass: "የይለፍ ቃል ቀይር ✔", tgPost: "✈️ ወደ ቴሌግራም ግሩፕ ላክ",
      footTitle: "🇪🇹 ጌች የመኪና እቁብ • ታማኝ እና ግልጽ አሰራር",
      footSub: "በጌታቸው ፍቃዱ (ጌች) የሚመራ • ዕጣው በህዝብ ፊት በቀጥታ ይወጣል",
      footPhone: "📞 ድጋፍ / Support: 0924242419 / 0949503030"
    },
    en: {
      title: "Gech Car Ekub | ጌች የመኪና እቁብ", free: "Free", pend: "Pending", taken: "Taken",
      back: "⬅ Back", next: "Next ➡", price: "Ticket Price: ", chooseCar: "🚗 Choose Car",
      bookTitle: "Reserve Number #", name: "Full Name:", phone: "Phone Number:", toPay: "Proceed to Payment ➡",
      proof: "Upload Payment Screenshot:", submit: "Submit Payment Proof ✔", cancel: "Cancel",
      admTitle: "⚙️ Admin Panel", exit: "Exit",
      mCars: "1. 🚗 Cars to Sell", mSold: "2. 🎟 Tickets Sold", mSet: "3. 🔒 Settings",
      c1Head: "Car 1 Details", c2Head: "Car 2 Details", saveCars: "Save Cars ✔",
      pendHead: "Pending Approvals:", buyersHead: "Ticket Buyers List:",
      newPass: "Change Admin Password:", savePass: "Save Password ✔", tgPost: "✈️ Post Board to TG Group",
      footTitle: "🇪🇹 Gech Car Ekub • Trusted & Transparent",
      footSub: "Managed by Getachew Fikadu (Gech) • Live Public Draw in Addis Ababa",
      footPhone: "📞 Direct Support: 0924242419 / 0949503030"
    },
    om: {
      title: "Ukkubii Konkolaataa Gech", free: "Banaa", pend: "Adeemsa Irra", taken: "Qabameera",
      back: "⬅ Duubatti", next: "Kan Itti Aanu ➡", price: "Gatii Tikeetii: ", chooseCar: "🚗 Konkolaataa Filadhu",
      bookTitle: "Lakkoofsa Qabadhu #", name: "Maqaa Guutuu:", phone: "Lakkoofsa Bilbilaa:", toPay: "Gara Kaffaltiitti Darbi ➡",
      proof: "Suuraa Ragaa Kaffaltii Galchi:", submit: "Kaffaltii Mirkaneessi ✔", cancel: "Cufi",
      admTitle: "⚙️ Kutaa Bulchiinsaa", exit: "Ba'i",
      mCars: "1. 🚗 Konkolaattota Gurguraman", mSold: "2. 🎟 Tikeetota Gurguraman", mSet: "3. 🔒 Qindaa'inoota",
      c1Head: "Konkolaataa 1 (Car 1)", c2Head: "Konkolaataa 2 (Car 2)", saveCars: "Olkaa'i ✔",
      pendHead: "Eeyyama Eegaa Kan Jiran:", buyersHead: "Tarree Bitattoota Tikeetii:",
      newPass: "Jecha Darbii Jijjiiri:", savePass: "Jecha Darbii Olkaa'i ✔", tgPost: "✈️ Gara Garee TG Ergi",
      footTitle: "🇪🇹 Ukkubii Konkolaataa Gech • Amanamaa fi Ifa",
      footSub: "Getachew Fikadu (Gech) tiin kan hogganamu • Carraan uummata duratti ba'a",
      footPhone: "📞 Deeggarsa Kallattii: 0924242419 / 0949503030"
    }
  };
  function setLang(lang, btn) {
    curLang = lang;
    document.querySelectorAll('.lang-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    const t = i18n[lang];
    document.getElementById('appTitle').innerText = t.title;
    document.getElementById('lblFree').innerText = t.free;
    document.getElementById('lblPend').innerText = t.pend;
    document.getElementById('lblTaken').innerText = t.taken;
    document.getElementById('btnBack').innerText = t.back;
    document.getElementById('btnNext').innerText = t.next;
    document.getElementById('btnChooseCar').innerText = t.chooseCar;
    document.getElementById('selectCarModalTitle').innerText = t.chooseCar;
    document.getElementById('lblName').innerText = t.name;
    document.getElementById('lblPhone').innerText = t.phone;
    document.getElementById('btnToPay').innerText = t.toPay;
    document.getElementById('lblProof').innerText = t.proof;
    document.getElementById('btnSubmitPay').innerText = t.submit;
    document.getElementById('btnCancel').innerText = t.cancel;
    document.getElementById('btnCloseCarModal').innerText = t.cancel;
    document.getElementById('admHeaderTitle').innerText = t.admTitle;
    document.getElementById('btnExitAdm').innerText = t.exit;
    document.getElementById('menuBtnCars').innerText = t.mCars;
    document.getElementById('menuBtnSold').innerText = t.mSold;
    document.getElementById('menuBtnSettings').innerText = t.mSet;
    document.getElementById('subCarsTitle').innerText = t.mCars;
    document.getElementById('subSoldTitle').innerText = t.mSold;
    document.getElementById('subSetTitle').innerText = t.mSet;
    document.getElementById('lblCar1Head').innerText = t.c1Head;
    document.getElementById('lblCar2Head').innerText = t.c2Head;
    document.getElementById('btnSaveCars').innerText = t.saveCars;
    document.getElementById('lblPendHead').innerText = t.pendHead;
    document.getElementById('lblBuyersHead').innerText = t.buyersHead;
    document.getElementById('lblNewPass').innerText = t.newPass;
    document.getElementById('btnSavePass').innerText = t.savePass;
    document.getElementById('btnTgPost').innerText = t.tgPost;
    document.getElementById('btnBackAdm1').innerText = t.back;
    document.getElementById('btnBackAdm2').innerText = t.back;
    document.getElementById('btnBackAdm3').innerText = t.back;
    document.getElementById('footTitle').innerText = t.footTitle;
    document.getElementById('footSub').innerText = t.footSub;
    document.getElementById('footPhone').innerText = t.footPhone;
    updateActiveCarUI();
  }

  function updateActiveCarUI() {
    const car = cars[activeCarId];
    document.getElementById('activeCarBadge').innerText = `★ ${car.name}`;
    document.getElementById('priceDisplay').innerText = i18n[curLang].price + car.price.toLocaleString() + " ETB";
    const canvas = document.getElementById('carCanvas');
    canvas.style.backgroundImage = car.photo ? `linear-gradient(rgba(0,0,0,0.35), rgba(0,0,0,0.55)), url('${car.photo}')` : 'none';
    renderBoard();
  }

  function openCarSelector() {
    const box = document.getElementById('carOptionsContainer');
    box.innerHTML = '';
    [1, 2].forEach(id => {
      const c = cars[id];
      box.innerHTML += `
        <div class="car-select-card ${id === activeCarId ? 'selected' : ''}" onclick="selectCar(${id})">
          <img class="car-thumb" src="${c.photo || '/gech.jpg'}">
          <div>
            <div style="font-weight:900; font-size:0.9rem;">${c.name}</div>
            <div style="color:#d90429; font-weight:800; font-size:0.82rem;">${c.price.toLocaleString()} ETB (${c.total} Tickets)</div>
          </div>
        </div>`;
    });
    document.getElementById('carSelectModal').style.display = 'flex';
  }

  function selectCar(id) {
    activeCarId = id;
    currentPage = 1;
    document.getElementById('carSelectModal').style.display = 'none';
    updateActiveCarUI();
  }

  function renderBoard() {
    const car = cars[activeCarId];
    const board = document.getElementById('board');
    board.innerHTML = '';
    const totalPages = Math.max(1, Math.ceil(car.total / perPage));
    if (currentPage > totalPages) currentPage = totalPages;
    const start = (currentPage - 1) * perPage + 1;
    const end = Math.min(currentPage * perPage, car.total);

    for (let i = start; i <= end; i++) {
      const div = document.createElement('div');
      const info = car.tickets[i];
      const status = info ? info.status : 'free';
      div.className = 'num ' + status;
      div.innerText = String(i).padStart(2, '0');
      if (status === 'free') div.onclick = () => openBooking(i);
      board.appendChild(div);
    }
    document.getElementById('pageIndicator').innerText = `${currentPage} / ${totalPages}`;
    document.getElementById('btnBack').disabled = (currentPage <= 1);
    document.getElementById('btnNext').disabled = (currentPage >= totalPages);
  }

  function changePage(delta) { currentPage += delta; renderBoard(); }

  function openBooking(num) {
    selectedNum = num;
    document.getElementById('modalTitle').innerText = i18n[curLang].bookTitle + String(num).padStart(2, '0');
    document.getElementById('payAmountText').innerText = cars[activeCarId].price.toLocaleString() + " ETB";
    document.getElementById('stepDetails').classList.remove('hidden');
    document.getElementById('stepPayment').classList.add('hidden');
    document.getElementById('buyerName').value = '';
    document.getElementById('buyerPhone').value = '';
    document.getElementById('bookingModal').style.display = 'flex';
  }

  function goToPayment() {
    if (!document.getElementById('buyerName').value.trim() || !document.getElementById('buyerPhone').value.trim()) {
      alert('Please enter Name and Phone'); return;
    }
    document.getElementById('stepDetails').classList.add('hidden');
    document.getElementById('stepPayment').classList.remove('hidden');
  }

  function submitBooking() {
    const fileInput = document.getElementById('proofFile');
    if (!fileInput.files.length) { alert('Please attach payment screenshot'); return; }
    const reader = new FileReader();
    reader.onload = function(e) {
      cars[activeCarId].tickets[selectedNum] = {
        status: 'pending',
        name: document.getElementById('buyerName').value.trim(),
        phone: document.getElementById('buyerPhone').value.trim(),
        proofImg: e.target.result
      };
      closeModal(); renderBoard();
    };
    reader.readAsDataURL(fileInput.files[0]);
  }

  function closeModal() { document.getElementById('bookingModal').style.display = 'none'; }
  function openAdminGate() {
    document.getElementById('adminPassInput').value = '';
    document.getElementById('loginModal').style.display = 'flex';
  }

  function verifyAdmin() {
    if (document.getElementById('adminPassInput').value === adminPassword) {
      document.getElementById('loginModal').style.display = 'none';
      document.getElementById('userView').classList.add('hidden');
      document.getElementById('adminView').classList.remove('hidden');
      backToAdminMenu();
    } else { alert('Wrong Password!'); }
  }

  function exitAdmin() {
    document.getElementById('adminView').classList.add('hidden');
    document.getElementById('userView').classList.remove('hidden');
    updateActiveCarUI();
  }

  function showAdminSub(secId) {
    document.getElementById('adminMainMenu').classList.add('hidden');
    ['secCars', 'secSold', 'secSettings'].forEach(id => document.getElementById(id).classList.add('hidden'));
    document.getElementById(secId).classList.remove('hidden');

    if (secId === 'secCars') {
      document.getElementById('c1Name').value = cars[1].name;
      document.getElementById('c1Price').value = cars[1].price;
      document.getElementById('c1Total').value = cars[1].total;
      document.getElementById('c2Name').value = cars[2].name;
      document.getElementById('c2Price').value = cars[2].price;
      document.getElementById('c2Total').value = cars[2].total;
    } else if (secId === 'secSold') {
      renderSoldForCar(1);
    }
  }

  function backToAdminMenu() {
    ['secCars', 'secSold', 'secSettings'].forEach(id => document.getElementById(id).classList.add('hidden'));
    document.getElementById('adminMainMenu').classList.remove('hidden');
  }

  function uploadCarImg(carId, event) {
    const file = event.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = e => { cars[carId].photo = e.target.result; };
    reader.readAsDataURL(file);
  }

  function saveCarsConfig() {
    cars[1].name = document.getElementById('c1Name').value || "Car 1";
    cars[1].price = parseInt(document.getElementById('c1Price').value) || 7500;
    cars[1].total = parseInt(document.getElementById('c1Total').value) || 60;
    cars[2].name = document.getElementById('c2Name').value || "Car 2";
    cars[2].price = parseInt(document.getElementById('c2Price').value) || 5000;
    cars[2].total = parseInt(document.getElementById('c2Total').value) || 45;
    alert('Car 1 & Car 2 Updated!');
  }

  function renderSoldForCar(carId) {
    adminSoldCarId = carId;
    document.getElementById('tabSoldC1').style.background = carId === 1 ? '#d90429' : '#111';
    document.getElementById('tabSoldC2').style.background = carId === 2 ? '#d90429' : '#111';

    const pendDiv = document.getElementById('pendingList');
    const buyersDiv = document.getElementById('buyersList');
    pendDiv.innerHTML = ''; buyersDiv.innerHTML = '';
    const tks = cars[carId].tickets;
    let pCount = 0, bCount = 0;

    Object.keys(tks).forEach(num => {
      const item = tks[num];
      if (item.status === 'pending') {
        pCount++;
        pendDiv.innerHTML += `<div class="pending-item">
          <b>#${String(num).padStart(2,'0')}</b> — ${item.name} (${item.phone})
          ${item.proofImg ? `<br><img src="${item.proofImg}" style="width:100%; max-height:110px; object-fit:cover; border-radius:6px; margin-top:6px;">` : ''}
          <div class="row-btns">
            <button class="btn-approve" onclick="approveTicket(${carId}, ${num})">✔ Approve</button>
            <button class="btn-reject" onclick="rejectTicket(${carId}, ${num})">✖ Reject</button>
          </div></div>`;
      } else if (item.status === 'taken') {
        bCount++;
        buyersDiv.innerHTML += `<div class="buyer-row"><b>#${String(num).padStart(2,'0')}</b> — ${item.name} | 📞 <b>${item.phone}</b></div>`;
      }
    });
    if (pCount === 0) pendDiv.innerHTML = '—';
    if (bCount === 0) buyersDiv.innerHTML = '—';
  }

  function approveTicket(carId, num) { cars[carId].tickets[num].status = 'taken'; renderSoldForCar(carId); }
  function rejectTicket(carId, num) { delete cars[carId].tickets[num]; renderSoldForCar(carId); }
  function postToTelegram() { alert('✈️ Bot Preview: Active Car Board posted to Gech Car Ekub Telegram Group!'); }

  function changePassword() {
    const np = document.getElementById('newPassInput').value.trim();
    if (np.length < 4) { alert('Min 4 characters'); return; }
    adminPassword = np;
    localStorage.setItem('gech_admin_pass', np);
    document.getElementById('newPassInput').value = '';
    alert('Password Updated!');
  }

  updateActiveCarUI();
</script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_PAGE)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
