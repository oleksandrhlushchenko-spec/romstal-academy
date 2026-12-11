/**
 * Академія Ромстал: приймає результати тестів із сайту і записує їх у цю Google Таблицю.
 * Встановлення: див. README.md поруч.
 */
var SHEET = 'Результати';
var HEAD = ['Дата і час', 'Ім’я', 'Компанія', 'Email', 'Урок', 'Назва уроку', 'Бали', 'З', '%', 'Складено', 'Спроба', 'Хвилин', 'Відповіді (1 = вірно)', 'Мова'];

function sheet_() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sh = ss.getSheetByName(SHEET) || ss.insertSheet(SHEET);
  if (sh.getLastRow() === 0) {
    sh.appendRow(HEAD);
    sh.getRange(1, 1, 1, HEAD.length).setFontWeight('bold').setBackground('#31aee8').setFontColor('#ffffff');
    sh.setFrozenRows(1);
  }
  return sh;
}

function doPost(e) {
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var d = JSON.parse(e.postData.contents);
    var s = function (v, n) { return String(v == null ? '' : v).slice(0, n || 200); };
    sheet_().appendRow([
      new Date(d.ts || Date.now()), s(d.name), s(d.company), s(d.email), Number(d.lesson) || '', s(d.lessonTitle),
      Number(d.score) || 0, Number(d.total) || 0, Number(d.percent) || 0, d.passed ? 'так' : 'ні',
      Number(d.attempt) || 1, Number(d.minutes) || '', "'" + s(d.answers, 100), s(d.lang, 5)
    ]);
    return ContentService.createTextOutput('ok');
  } finally {
    lock.releaseLock();
  }
}

function doGet() {
  return ContentService.createTextOutput('Romstal Academy results endpoint is running.');
}

/** Запустіть один раз вручну, щоб створити аркуш із заголовками. */
function setup() { sheet_(); }
