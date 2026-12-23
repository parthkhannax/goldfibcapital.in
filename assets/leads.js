// Sends enquiries to HubSpot. Resolves true only when HubSpot confirms the submission.
// FORM is the ID of the HubSpot form in portal 247824830 with these fields:
// email, firstname, company, message. Leave it empty to make every form fall back to email.
(function () {
  'use strict';
  var PORTAL = '247824830', FORM = '';
  window.gfSendLead = function (lead) {
    if (!FORM || !window.fetch) return Promise.resolve(false);
    var fields = ['email', 'firstname', 'company', 'message'].filter(function (k) { return lead[k]; })
      .map(function (k) { return { objectTypeId: '0-1', name: k, value: String(lead[k]) }; });
    var context = { pageUri: location.href, pageName: document.title };
    var cookie = document.cookie.match(/hubspotutk=([^;]+)/);
    if (cookie) context.hutk = cookie[1];
    return fetch('https://api-na2.hsforms.com/submissions/v3/integration/submit/' + PORTAL + '/' + FORM, {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ fields: fields, context: context })
    }).then(function (r) { return r.ok; }, function () { return false; });
  };
})();
