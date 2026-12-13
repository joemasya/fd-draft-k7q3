/* Офлайн-режим: приложение один раз сохраняется в телефоне и открывается без интернета. */
var CACHE='fd-c8258714';
var SHELL=['./','./index.html','./config.js','./manifest.webmanifest','./icon-192.png','./icon-512.png','./apple-touch-icon.png'];
self.addEventListener('install',function(e){e.waitUntil(caches.open(CACHE).then(function(c){return c.addAll(SHELL)}).then(function(){return self.skipWaiting()}))});
self.addEventListener('activate',function(e){e.waitUntil(caches.keys().then(function(ks){return Promise.all(ks.filter(function(k){return k!==CACHE}).map(function(k){return caches.delete(k)}))}).then(function(){return self.clients.claim()}))});
self.addEventListener('fetch',function(e){
  var u=new URL(e.request.url);
  if(e.request.method!=='GET'||u.hostname.indexOf('supabase.co')>=0)return;
  if(u.hostname.indexOf('fonts.g')===0){e.respondWith(caches.open(CACHE).then(function(c){return c.match(e.request).then(function(r){return r||fetch(e.request).then(function(n){c.put(e.request,n.clone());return n})})}));return}
  if(u.origin!==self.location.origin)return;
  e.respondWith(caches.open(CACHE).then(function(c){
    return c.match(e.request,{ignoreSearch:true}).then(function(hit){
      var net=fetch(e.request).then(function(n){if(n&&n.ok)c.put(e.request,n.clone());return n}).catch(function(){return hit||c.match('./index.html')});
      return hit||net;
    });
  }));
});
