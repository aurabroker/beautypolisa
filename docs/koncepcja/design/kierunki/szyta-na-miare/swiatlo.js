/* Światło na skórze klapy i na kieszeniach pod nią.
   Klapa (WebGL2): to samo zdjęcie, kadr i skala co tło w CSS, a na nim słońce wpadające przez okno ze szprosami.
   moc = 0 daje dokładnie zdjęcie, więc płótno zastępuje je bez skoku barwy. Bez WebGL2 zostaje zdjęcie. */
class Swiatlo {
  static OKNO = `
const float PI=3.14159265;
float cdf(float x){return .5+.5*tanh(clamp(1.2*x,-8.,8.));}
float pas(float v,float s,float w){return cdf((v+w*.5)/s)-cdf((v-w*.5)/s);}          /* cień szprosa rozmyty półcieniem: im dalej od okna, tym słabszy */
float ziarno(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
  #define H(q) fract(sin(dot(q,vec2(127.1,311.7)))*43758.5453)
  return mix(mix(H(i),H(i+vec2(1,0)),f.x),mix(H(i+vec2(0,1)),H(i+vec2(1,1)),f.x),f.y);}
/* o: róg plamy w pikselach, kt: kierunek promieni, sk: skala okna */
vec2 slonce(vec2 p,vec2 o,vec2 kt,float sk){
  vec2 d=vec2(cos(kt.x),sin(kt.x)),w=vec2(cos(kt.x+kt.y),sin(kt.x+kt.y)),q=(p-o)/sk;
  float wy=1./(d.x*w.y-d.y*w.x),a=(q.x*w.y-q.y*w.x)*wy,b=(d.x*q.y-d.y*q.x)*wy;
  float s=(7.+.030*max(a,0.))*mix(.72,1.,smoothstep(.40,.80,sk));
  const float B=168.,A=430.;
  float m=(cdf(b/s)-cdf((b-3.*B)/s))*(cdf((a+40.)/s)-cdf((a-3.*A)/(s*1.5)));
  m*=1.-.94*pas(b-B,s,25.);m*=1.-.94*pas(b-2.*B,s,25.);m*=1.-.92*pas(a-A,s*1.1,34.);m*=1.-.92*pas(a-2.*A,s*1.1,36.);
  m*=.86+.28*ziarno(vec2(a*.0042,b*.034))*(.6+.8*ziarno(vec2(a*.009+7.,b*.013)));     /* stara szyba: światło lekko faluje */
  m*=mix(1.,.56,smoothstep(80.,1050.,a));
  vec2 h=(vec2(a,b)-vec2(200.,1.45*B))/vec2(330.,190.);m*=.90+.42*exp(-dot(h,h));                 /* najjaśniej tam, gdzie słońce pada najprościej */
  vec2 c=(q-(d*A+w*1.5*B))/vec2(760.,430.);
  return vec2(clamp(m,0.,1.4),exp(-dot(c,c)*1.5));}`;

  constructor(klapa, { skora, rabek, pory }) {
    this.klapa = klapa; this.obrazy = { skora, rabek, pory };
    this.moc = 0; this.x = 0; this.wysokosc = 0; this.uniesienie = 0; this.sciag = 0; this.cienie = 0; this.brzeg = [0, 0, 0, 0, 0]; this.gotowe = false;
    const c = this.c = document.createElement('canvas'); c.className = 'lampa'; c.setAttribute('aria-hidden', 'true');
    const g = this.g = c.getContext('webgl2', { alpha: true, premultipliedAlpha: true, antialias: false, powerPreference: 'low-power' });
    if (!g) return;
    c.addEventListener('webglcontextlost', () => { this.gotowe = false; c.remove(); klapa.classList.remove('klapa--gl'); });   // dalej prowadzi ruch.js
    const F = `#version 300 es
precision highp float;out vec4 o;
uniform sampler2D t,r,z;uniform vec2 okno,zd,plama,kat;uniform vec4 hot;uniform vec2 kadr,gran;uniform float R,tlo,dol,sk,moc,uni,sciag,cie,sila;uniform float brz[5];uniform vec4 nap[4];uniform float suf[4];
${Swiatlo.OKNO}
const vec3 LU=vec3(.2126,.7152,.0722);
vec3 lin(vec3 c){return pow(c,vec3(2.2));}
vec3 gam(vec3 c){return pow(max(c,0.),vec3(1./2.2));}
float krawedz(float x){float s=clamp(x,0.,1.)*4.;int i=int(min(floor(s),3.));float f=s-float(i);
  float a=brz[max(i-1,0)],b=brz[i],c=brz[i+1],e=brz[min(i+2,4)];
  if(i==0)a=2.*b-c;if(i==3)e=2.*c-b;
  return b+.5*f*(c-a+f*(2.*a-5.*b+4.*c-e+f*(3.*(b-c)+e-a)));}
void main(){
  vec2 p=vec2(gl_FragCoord.x/R,okno.y-gl_FragCoord.y/R);
  float ye=dol+krawedz(p.x/okno.x)+1.,od=ye-p.y;                       /* odległość od brzegu klapy */
  float kry=clamp(od*R+.5,0.,1.);
  /* cień klapy na zamszu i narzędziach: przy uniesieniu szerszy, miększy i jaśniejszy */
  float sz=mix(66.,190.,uni),s=clamp(-od/sz,0.,1.),kon=exp(max(od,-400.)/mix(5.,30.,uni))*mix(.42,.10,uni);
  float ca=(pow(1.-s,2.2)*mix(.52,.46,uni)+kon)*cie;ca=od>1.?ca*0.+cie*.9:ca;
  vec4 cien=vec4(mix(vec3(46.,29.,6.),vec3(3.,9.,24.),smoothstep(gran.x,gran.y,p.y))/255.*ca,ca);   /* na zamszu ciepły, na granatowej skórze chłodny: cień przyciemnia, a nie zmienia barwy */
  if(kry<=0.){o=cien;return;}
  /* skóra przy brzegu zbiera się, gdy klapa rusza */
  float zb=exp(-max(od,0.)/120.);
  vec2 q=vec2(p.x,p.y+sciag*zb),w=q/tlo*vec2(1.,zd.x/zd.y)/kadr;
  vec3 k=texture(t,w).rgb,n=textureLod(t,w,4.).rgb,m=textureLod(t,w,6.).rgb;
  vec2 rw=vec2(p.x/978.,1.-od/70.5);
  vec4 rb=rw.y>0.?texture(r,vec2(rw.x,min(rw.y,.996))):vec4(0.);
  vec3 kol=mix(k,rb.rgb,rb.a);
  /* faktura: załamania skóry ze zdjęcia i pory z tej samej skóry. Każda nierówność ma stronę jasną, zwróconą do okna, i słabszą ciemną */
  float z0=clamp((log(dot(k,LU)+.012)-log(dot(mix(n,m,.35),LU)+.012))*9.,-3.,3.);
  vec2 gz=q/tlo*2560./vec2(960.,640.);
  float por=(texture(z,gz).r-.4608)*7.8,det=(z0<0.?z0*.34:z0*.62)+por*.80;
  det=det<0.?det*.80:det;
  /* krawędzie światła załamują się na nierównościach */
  vec2 pw=p+vec2(.5,.86)*det*1.1+7.*vec2(ziarno(p*.011)-.5,ziarno(p*.013+9.)-.5);
  vec2 sl=slonce(pw,plama,kat,sk);
  float S=sl.x*sila,P=sl.y*sila;
  float grz=.60+.40*(kat.x-.55);                                       /* światło ślizga się po skórze: faktura mocniejsza niż w cieniu */
  vec3 A=lin(mix(m,n,.35)),K=lin(kol);A=mix(A,dot(A,LU)*vec3(.58,.95,2.72),.85);       /* w mocnym świetle barwa skóry jest czysta, bez plam z kompresji zdjęcia */
  /* połysk lica: szeroki i miękki, mocniejszy tam, gdzie słońce odbija się do oka, i na zagięciu nad brzegiem; skóra lekko faluje, więc nigdzie nie jest równy */
  vec2 lp=(p-hot.xy)/hot.zw,fp=q/tlo*1440.;
  float lob=exp(-dot(lp,lp)),rol=exp(-pow((max(od,0.)-104.)/64.,2.)),fala=.42+.80*ziarno(fp*vec2(.0052,.0088)+3.)+.42*ziarno(fp*vec2(.017,.026)+11.);
  float pol=(S*(.05+1.30*lob+.50*rol)+.09*P*(lob+.35))*fala;
  vec3 sl0=A*vec3(3.45,2.95,2.50)*S*(.64+.46*lob+.20*rol),po0=vec3(.505,.545,.92)*pol*.31;
  /* sufit jasności przy napisach: kolor nici ma na tej skórze co najmniej 4,5:1, nagłówek 3:1. Liczony z gładkiego światła, więc faktura zostaje */
  float G1=.46;
  for(int i=0;i<4;i++){vec2 e=abs(p-nap[i].xy)-nap[i].zw;float bd=max(0.,length(max(e,0.))+(ziarno(p*.021+float(i)*5.)-.6)*34.)/112.,bz=exp(-bd*bd);G1=min(G1,mix(.46,suf[i],bz));}   /* bez ostrej granicy: skóra po prostu łapie tam mniej słońca */
  po0*=.22+.78*smoothstep(.12,.46,G1);
  vec3 cn=mix(vec3(1.),vec3(.78,.84,.95)+.30*P*vec3(1.05,1.,.95),moc);
  float Yg=dot(A*cn+(sl0+po0)*moc,LU),Gs=G1*.74,Gd=Gs*.5,f=Yg<Gd?1.:(Gd+(Gs-Gd)*(1.-exp(-(Yg-Gd)/(Gs-Gd))))/Yg;
  float cz=max(.16,1.+grz*1.12*det),cp=max(.05,1.+.62*det),bl=clamp(det-.35,0.,3.);bl*=bl;
  vec3 lico=(lin(k)*cn+(sl0*cz+po0*cp+vec3(1.,.90,.80)*(S*(.012+.046*lob+.018*rol)+P*.0030)*bl)*moc)*mix(1.,f,moc);
  float Y=dot(lico,LU),G0=G1*.72,Yn=Y<G0?Y:G0+(G1-G0)*(1.-exp(-(Y-G0)/(G1-G0)));
  lico*=mix(1.,Yn/max(Y,1e-4),moc);
  /* wywinięty brzeg ze ściegiem: wałek łapie światło u góry */
  float wal=smoothstep(34.,20.,od)*smoothstep(4.,16.,od),nit=smoothstep(.16,.42,dot(kol,LU));
  K=mix(K,dot(K,LU)*vec3(.46,.94,3.05),.55*(1.-nit)*moc);
  vec3 rant=K*mix(vec3(1.),vec3(.80,.86,.96)+.26*P+S*mix(vec3(3.3,2.6,1.5)*(1.+.6*wal),vec3(.62,.55,.38),nit),moc);
  rant+=vec3(1.,.845,.64)*S*wal*(.016+.05*max(dot(kol,LU)-.2,0.))*moc*(1.-nit);
  vec3 c=mix(lico,rant,rb.a);
  /* uniesiony brzeg odgina się do światła */
  float od2=max(od,0.),gb=exp(-pow((od2-58.)/34.,2.)),gc=exp(-pow((od2-138.)/46.,2.));
  c*=1.+uni*(.85*gb-.34*gc)*mix(1.,.35,nit*rb.a);
  c+=vec3(.55,.70,1.)*uni*gb*.006;
  vec3 kon2=gam(c);
  kon2=mix(kol,kon2,max(moc,clamp(uni*4.,0.,1.)));
  kon2+=(fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5)/255.*moc;
  o=mix(cien,vec4(kon2,1.),kry);}`;
    this.P = this.program(g, F);
    for (const [i, n] of ['t', 'r', 'z'].entries()) g.uniform1i(this.u(n), i);
    g.enable(g.SCISSOR_TEST);
  }
  program(g, F) {
    const sh = (ty, s) => { const x = g.createShader(ty); g.shaderSource(x, s); g.compileShader(x); return x; };
    const P = g.createProgram(), a = sh(g.VERTEX_SHADER, '#version 300 es\nin vec2 p;void main(){gl_Position=vec4(p,0,1);}'), b = sh(g.FRAGMENT_SHADER, F);
    g.attachShader(P, a); g.attachShader(P, b); g.bindAttribLocation(P, 0, 'p'); g.linkProgram(P);
    if (!g.getProgramParameter(P, g.LINK_STATUS)) throw Error('Swiatlo: ' + (g.getShaderInfoLog(b) || g.getProgramInfoLog(P)));
    g.useProgram(P); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.vertexAttribPointer(0, 2, g.FLOAT, false, 0, 0);
    return P;
  }
  u(n) { return (this.U ??= {})[n] ??= this.g.getUniformLocation(this.P, n); }

  /* przed(): co zrobić, gdy obrazy są już rozkodowane, a jeszcze nie w karcie. Każda tekstura w osobnej klatce, żeby nie zatrzymać strony */
  async wczytaj(przed) {
    if (!this.g) return false;
    const g = this.g, ob = src => new Promise((ok, zle) => { const i = new Image(); i.onload = () => (i.decode ? i.decode().catch(() => 0) : Promise.resolve()).then(() => ok(i)); i.onerror = zle; i.src = src; });
    try {
      const im = await Promise.all([ob(this.obrazy.skora), ob(this.obrazy.rabek), ob(this.obrazy.pory)]);
      this.skora = im[0]; this.zd = [im[0].naturalWidth, im[0].naturalHeight];
      await przed?.();
      const maly = this.wycinek(), bm = await Promise.all([this.bitmapa(im[0], maly), this.bitmapa(im[1]), this.bitmapa(im[2])]); this.kadr = maly;
      for (const [n, b] of bm.entries()) { this.tekstura(n, b); if (n < 2) await new Promise(r => requestAnimationFrame(r)); }
    } catch { return false; }
    return this.gotowe = !g.isContextLost();
  }
  /* telefon pokazuje mały wycinek dużego zdjęcia skóry: do karty idzie tylko on */
  wycinek() { return this.szer < 761 ? [Math.min(1, (this.szer + 16) / this.tlo), Math.min(1, (this.wys + 40) / this.tlo * this.zd[0] / this.zd[1])] : [1, 1]; }
  async bitmapa(i, [a, b] = [1, 1]) { try { return await createImageBitmap(i, 0, 0, Math.round(i.naturalWidth * a), Math.round(i.naturalHeight * b), { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }); } catch { return i; } }
  tekstura(n, b) {
    const g = this.g, ty = g.TEXTURE_2D; this.T ??= [];
    if (this.T[n]) g.deleteTexture(this.T[n]);
    g.activeTexture(g.TEXTURE0 + n); g.bindTexture(ty, this.T[n] = g.createTexture());
    g.texImage2D(ty, 0, g.RGBA, g.RGBA, g.UNSIGNED_BYTE, b); g.generateMipmap(ty); b.close?.();
    g.texParameteri(ty, g.TEXTURE_MIN_FILTER, g.LINEAR_MIPMAP_LINEAR);
    g.texParameteri(ty, g.TEXTURE_WRAP_S, n ? g.REPEAT : g.MIRRORED_REPEAT); g.texParameteri(ty, g.TEXTURE_WRAP_T, n === 2 ? g.REPEAT : n === 1 ? g.CLAMP_TO_EDGE : g.MIRRORED_REPEAT);
  }

  /* dol: spoczynkowy brzeg klapy w px od góry płótna; zapas: ile miejsca pod nim (ruch i cień) */
  rozmiar(szer, dol, zapas) {
    const R = Math.min(szer < 700 ? 2 : 1.6, devicePixelRatio || 1) * (this.tempo ?? 1), h = Math.ceil(dol + zapas);
    if (this.szer === szer && this.dol === dol && this.zapas === zapas && this.R === R) return;
    Object.assign(this, { szer, dol, wys: h, R, zapas });
    if (this.gotowe) { const w = this.wycinek(); if (w[0] > this.kadr[0] + .002 || w[1] > this.kadr[1] + .002) { this.kadr = w; this.tekstura(0, this.skora); this.kadr = [1, 1]; } }   // obrócony telefon: całe zdjęcie
    this.c.width = Math.round(szer * R); this.c.height = Math.round(h * R); this.c.style.width = szer + 'px'; this.c.style.height = this.c.height / R + 'px'; this.wys = this.c.height / R;
  }
  /* położenie słońca: 0 = przed oknem z lewej, 1 = spoczynek; przesun: poprawka od kursora albo przewijania (px) */
  slonce(x, px = 0, py = 0) {
    const W = this.szer, sk = this.sk = W < 761 ? Math.max(.40, W / 930) : W < 1181 ? .8 : Math.min(1.35, W / 1440);
    const kat = .68 - .13 * x - px / sk * .00016;
    this.kat = [kat, 1.33 + .05 * x];
    const cel = W < 761 ? [W * .30, -this.dol * .34] : [W * .335, -this.dol * .30];
    const start = [W < 761 ? -720 * sk : -690 * sk, cel[1] + this.dol * .10];
    this.plama = [start[0] + (cel[0] - start[0]) * x + px, start[1] + (cel[1] - start[1]) * x + py];
    this.hot = [this.plama[0] + W * (W < 761 ? .34 : .365) - px * .15, this.plama[1] + this.dol * (W < 761 ? .5 : .42), W * (W < 761 ? .52 : .27), this.dol * .60];   // tu słońce odbija się prosto do oka
  }
  rysuj() {
    if (!this.gotowe || !this.szer) return;
    const g = this.g, W = this.c.width, H = this.c.height;
    g.viewport(0, 0, W, H); g.scissor(0, 0, W, H);
    g.uniform1f(this.u('R'), this.R); g.uniform2f(this.u('okno'), this.szer, this.wys); g.uniform2f(this.u('zd'), ...this.zd); g.uniform2f(this.u('kadr'), ...this.kadr); g.uniform2f(this.u('gran'), ...(this.gran ?? [9998, 9999]));
    g.uniform1f(this.u('tlo'), this.tlo); g.uniform1f(this.u('dol'), this.dol); g.uniform1f(this.u('sk'), this.sk);
    g.uniform2f(this.u('plama'), ...this.plama); g.uniform2f(this.u('kat'), ...this.kat); g.uniform4f(this.u('hot'), ...this.hot); g.uniform1f(this.u('sila'), this.sila ?? 1);
    g.uniform1f(this.u('moc'), this.moc); g.uniform1f(this.u('uni'), this.uniesienie); g.uniform1f(this.u('sciag'), this.sciag); g.uniform1f(this.u('cie'), this.cienie);
    g.uniform1fv(this.u('brz[0]'), this.brzeg);
    const n = this.napisy ?? []; for (let i = 0; i < 4; i++) { const [x, y, a, b, m] = n[i] ?? [-9999, -9999, 1, 1, .46]; g.uniform4f(this.u(`nap[${i}]`), x, y, a, b); g.uniform1f(this.u(`suf[${i}]`), m); }
    g.drawArrays(g.TRIANGLES, 0, 3);
  }
}

/* Poświata: to samo okno na kieszeniach i zamszu, które leżą niżej niż klapa, więc plama jest lekko przesunięta,
   a tuż pod brzegiem klapy słońca nie ma. Mały rozmiar wystarcza: światło jest miękkie. Nakładana trybem overlay (0,5 = bez zmian). */
class Poswiata {
  constructor(rodzic) {
    const c = this.c = document.createElement('canvas'); c.className = 'poswiata'; c.setAttribute('aria-hidden', 'true');
    const g = this.g = c.getContext('webgl2', { alpha: false, antialias: false, powerPreference: 'low-power' });
    if (!g) return;
    c.addEventListener('webglcontextlost', () => { this.gotowe = false; c.remove(); });
    this.P = Swiatlo.prototype.program.call(this, g, `#version 300 es
precision highp float;out vec4 o;uniform vec2 okno,plama,kat;uniform float K,sk,moc,uni,sila;uniform vec4 napis;
${Swiatlo.OKNO}
void main(){
  vec2 p=vec2(gl_FragCoord.x*K,okno.y-gl_FragCoord.y*K),d=vec2(cos(kat.x),sin(kat.x));
  vec2 s=slonce(vec2(p.x,p.y+okno.x)-d*26.*sk,plama,kat,sk);
  float od=smoothstep(mix(10.,40.,uni),mix(58.,130.,uni),p.y),S=s.x*od*sila;
  if(napis.z>0.){vec2 q=(p-napis.xy)/(napis.zw+vec2(20.,20.));q*=q;S*=1.-.97*exp(-dot(q*q,vec2(1.)));}   // nazwa na wybranej kieszeni: tam skóra na zdjęciu już jest jasna
  float cc=(1.-S)*(1.-.6*s.y)*sila*smoothstep(4.,76.,p.y);
  vec3 c=vec3(.5)+(S*vec3(.300,.235,.130)-cc*vec3(.030,.026,.016))*moc;
  o=vec4(c+(fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5)/255.+.0019,1.);}`);
    this.rodzic = rodzic; this.gotowe = true;                          // na stronę trafia dopiero z pierwszym rysunkiem: puste płótno jest czarne
  }
  u(n) { return Swiatlo.prototype.u.call(this, n); }
  rozmiar(szer, wys, dol) {
    if (this.szer === szer && this.wys === wys && this.dol === dol) return;
    const K = this.K = 2.5; Object.assign(this, { szer, wys, dol });
    this.c.width = Math.ceil(szer / K); this.c.height = Math.ceil(wys / K);
  }
  rysuj(s) {
    if (!this.gotowe || !this.szer) return;
    const g = this.g; g.viewport(0, 0, this.c.width, this.c.height);
    g.uniform2f(this.u('okno'), this.dol, this.wys); g.uniform2f(this.u('plama'), ...s.plama); g.uniform2f(this.u('kat'), ...s.kat);
    g.uniform1f(this.u('K'), this.K); g.uniform1f(this.u('sk'), s.sk); g.uniform1f(this.u('moc'), s.moc); g.uniform1f(this.u('uni'), s.uniesienie); g.uniform1f(this.u('sila'), s.sila ?? 1); g.uniform4f(this.u('napis'), ...(this.napis ?? [0, 0, 0, 0]));
    g.drawArrays(g.TRIANGLES, 0, 3);
    if (!this.c.parentNode && !g.isContextLost()) this.rodzic.after(this.c);
  }
}
