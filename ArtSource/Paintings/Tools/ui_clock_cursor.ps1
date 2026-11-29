# Recorta el reloj, sus agujas, la flecha de la meta y la mano del cursor
# de las hojas UI_ClockCursor_Line_F1-F3 (lineas, 3 frames) + UI_ClockCursor_Fill (fondo).
# Las hojas tienen fondo transparente. Salida en ArtSource/Export/UI.
# Uso: powershell -File ui_clock_cursor.ps1
$ErrorActionPreference = 'Stop'
$root = Split-Path (Split-Path (Split-Path $PSScriptRoot))
$src = Join-Path $root 'ArtSource\Paintings\Reference\UI'
$out = Join-Path $root 'ArtSource\Export\UI'
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @'
using System; using System.Drawing; using System.Drawing.Imaging; using System.Drawing.Drawing2D;
public class Px {
  public int W, H; public float[] R, G, B, A;   // straight alpha, 0..1
  public Px(int w, int h){ W=w; H=h; R=new float[w*h]; G=new float[w*h]; B=new float[w*h]; A=new float[w*h]; }
  public static Px Load(string p){
    using (var bm = new Bitmap(p)) {
      var px = new Px(bm.Width, bm.Height);
      var d = bm.LockBits(new Rectangle(0,0,bm.Width,bm.Height), ImageLockMode.ReadOnly, PixelFormat.Format32bppArgb);
      var buf = new byte[d.Stride*bm.Height]; System.Runtime.InteropServices.Marshal.Copy(d.Scan0, buf, 0, buf.Length); bm.UnlockBits(d);
      for (int y=0;y<bm.Height;y++) for (int x=0;x<bm.Width;x++){ int o=y*d.Stride+x*4, i=y*bm.Width+x;
        px.B[i]=buf[o]/255f; px.G[i]=buf[o+1]/255f; px.R[i]=buf[o+2]/255f; px.A[i]=buf[o+3]/255f; }
      return px; } }
  // line over fill, cropped
  public static Px Comp(Px line, Px fill, int x0, int y0, int w, int h){
    var o = new Px(w,h);
    for (int y=0;y<h;y++) for (int x=0;x<w;x++){ int sx=x0+x, sy=y0+y, i=y*w+x;
      if (sx<0||sy<0||sx>=line.W||sy>=line.H) continue; int j=sy*line.W+sx;
      float la=line.A[j], fa = fill==null?0:fill.A[j]; float oa = la + fa*(1-la);
      if (oa<=0) continue; o.A[i]=oa;
      float fr= fill==null?0:fill.R[j], fg= fill==null?0:fill.G[j], fb= fill==null?0:fill.B[j];
      o.R[i]=(line.R[j]*la + fr*fa*(1-la))/oa; o.G[i]=(line.G[j]*la + fg*fa*(1-la))/oa; o.B[i]=(line.B[j]*la + fb*fa*(1-la))/oa; }
    return o; }
  // borra lo que queda fuera de la caja bb (coordenadas de la hoja); ox,oy = origen del recorte
  public Px Keep(int ox, int oy, int[] bb){
    for (int y=0;y<H;y++) for (int x=0;x<W;x++){ int sx=ox+x, sy=oy+y; if (sx<bb[0]||sx>=bb[2]||sy<bb[1]||sy>=bb[3]) A[y*W+x]=0; }
    return this; }
  public Bitmap ToBitmap(){
    var bm = new Bitmap(W,H,PixelFormat.Format32bppArgb);
    var d = bm.LockBits(new Rectangle(0,0,W,H), ImageLockMode.WriteOnly, PixelFormat.Format32bppArgb);
    var buf = new byte[d.Stride*H];
    for (int y=0;y<H;y++) for (int x=0;x<W;x++){ int o=y*d.Stride+x*4, i=y*W+x;
      buf[o]=(byte)(Math.Min(1,B[i])*255); buf[o+1]=(byte)(Math.Min(1,G[i])*255); buf[o+2]=(byte)(Math.Min(1,R[i])*255); buf[o+3]=(byte)(Math.Min(1,A[i])*255); }
    System.Runtime.InteropServices.Marshal.Copy(buf,0,d.Scan0,buf.Length); bm.UnlockBits(d); return bm; }
  // draw a bitmap into a canvas of size (cw,ch) at destination rect after rotating by deg around its own center
  public static Bitmap Place(Bitmap src, int cw, int ch, float cx, float cy, float deg){
    var c = new Bitmap(cw,ch,PixelFormat.Format32bppArgb);
    using (var g = Graphics.FromImage(c)) { g.CompositingMode=CompositingMode.SourceOver; g.InterpolationMode=InterpolationMode.HighQualityBicubic; g.PixelOffsetMode=PixelOffsetMode.HighQuality;
      g.TranslateTransform(cx,cy); g.RotateTransform(deg); g.DrawImage(src, -src.Width/2f, -src.Height/2f, src.Width, src.Height); }
    return c; }
  public static Bitmap Scale(Bitmap src, int w, int h){
    var c = new Bitmap(w,h,PixelFormat.Format32bppArgb);
    using (var g = Graphics.FromImage(c)) { g.CompositingMode=CompositingMode.SourceCopy; g.InterpolationMode=InterpolationMode.HighQualityBicubic; g.PixelOffsetMode=PixelOffsetMode.HighQuality;
      using (var ia = new ImageAttributes()) { ia.SetWrapMode(WrapMode.TileFlipXY); g.DrawImage(src, new Rectangle(0,0,w,h), 0,0,src.Width,src.Height, GraphicsUnit.Pixel, ia); } }
    return c; }
  public static Bitmap Strip(Bitmap[] f){
    int w=f[0].Width, h=f[0].Height; var c=new Bitmap(w*f.Length,h,PixelFormat.Format32bppArgb);
    using (var g=Graphics.FromImage(c)) { g.CompositingMode=CompositingMode.SourceCopy; for(int i=0;i<f.Length;i++) g.DrawImage(f[i], new Rectangle(i*w,0,w,h)); }
    return c; }
  public static Bitmap Over(Bitmap a, Bitmap b){ var c=new Bitmap(a); using (var g=Graphics.FromImage(c)) { g.CompositingMode=CompositingMode.SourceOver; g.DrawImage(b,0,0,a.Width,a.Height);} return c; }
  // union alpha bbox inside a box over several sheets
  public static int[] BBox(Px[] s, int x0,int y0,int x1,int y1, float thr){
    int mx=int.MaxValue,my=int.MaxValue,Mx=-1,My=-1;
    foreach (var p in s) for (int y=Math.Max(0,y0);y<Math.Min(p.H,y1);y++) for (int x=Math.Max(0,x0);x<Math.Min(p.W,x1);x++)
      if (p.A[y*p.W+x]>thr){ if(x<mx)mx=x; if(y<my)my=y; if(x>Mx)Mx=x; if(y>My)My=y; }
    return new int[]{mx,my,Mx+1,My+1}; }
  // punta del dedo: el pixel opaco mas bajo dentro de una franja central de la caja
  public static int[] Tip(Px p, int[] bb, float f0, float f1){
    int xa = bb[0]+(int)((bb[2]-bb[0])*f0), xb = bb[0]+(int)((bb[2]-bb[0])*f1); int by=-1, bx=0;
    for (int y=bb[1];y<bb[3];y++) for (int x=xa;x<xb;x++) if (p.A[y*p.W+x]>0.5f && y>by){ by=y; bx=x; }
    return new int[]{bx,by}; }
  // centroid of alpha in the lowest 'frac' of a bbox (pivot dot of a clock hand)
  public static float[] BottomDot(Px[] s, int[] bb, float frac){
    int yStart = bb[3] - (int)((bb[3]-bb[1])*frac); double sx=0, sy=0, n=0;
    foreach (var p in s) for (int y=yStart;y<bb[3];y++) for (int x=bb[0];x<bb[2];x++){ float a=p.A[y*p.W+x]; if(a>0.3f){ sx+=x*a; sy+=y*a; n+=a; } }
    return new float[]{(float)(sx/n),(float)(sy/n)}; }
}
'@
$L = 1..3 | % { [Px]::Load((Join-Path $src "UI_ClockCursor_Line_F$_.png")) }
$F = [Px]::Load((Join-Path $src 'UI_ClockCursor_Fill.png'))
$all = @($L[0],$L[1],$L[2],$F)
$k = $L[0].W / 1414.0          # coordenadas de la vista previa (1414 de ancho) -> pixeles reales
function Box($x0,$y0,$x1,$y1){ [Px]::BBox($all,[int]($x0*$k),[int]($y0*$k),[int]($x1*$k),[int]($y1*$k),0.08) }
function Frames($x0,$y0,$w,$h,$useFill,$bb=$null){ 0..2 | % { $c=[Px]::Comp($L[$_], $(if($useFill){$F}else{$null}), $x0,$y0,$w,$h); if($bb){ $c=$c.Keep($x0,$y0,$bb) }; $c.ToBitmap() } }
function Save($bm,$name){ $p=Join-Path $out "$name.png"; $bm.Save($p,[System.Drawing.Imaging.ImageFormat]::Png); "OUT $name $($bm.Width)x$($bm.Height)" }

# ---------- reloj (aro + esfera), centrado ----------
$cb = Box 880 570 1320 1010
$ccx = ($cb[0]+$cb[2])/2.0; $ccy = ($cb[1]+$cb[3])/2.0
$S = [Math]::Max($cb[2]-$cb[0],$cb[3]-$cb[1]) + 16          # lado del cuadro del reloj (px de la hoja)
$x0=[int]($ccx-$S/2); $y0=[int]($ccy-$S/2)
$face = Frames $x0 $y0 $S $S $true
$T = 256; $sc = $T / $S                                        # px de textura por px de hoja
$faceS = $face | % { [Px]::Scale($_,$T,$T) }
Save ([Px]::Strip($faceS)) 'T_UI_ClockFace'

# ---------- agujas: cuadro centrado en el punto de giro, apuntando hacia arriba ----------
$hands=@{}
foreach ($h in @(@('Short',610,820,695,975),@('Long',715,760,815,965))) {
  $bb = Box $h[1] $h[2] $h[3] $h[4]
  $pv = [Px]::BottomDot($all,$bb,0.10)
  $r = 0; foreach($cx in $bb[0],$bb[2]){ foreach($cy in $bb[1],$bb[3]){ $r=[Math]::Max($r,[Math]::Sqrt(($cx-$pv[0])*($cx-$pv[0])+($cy-$pv[1])*($cy-$pv[1]))) } }
  $side = [int](2*$r+8)
  $fr = Frames ([int]($pv[0]-$side/2)) ([int]($pv[1]-$side/2)) $side $side $false $bb
  $ts = [int][Math]::Round($side*$sc)
  $frS = $fr | % { [Px]::Scale($_,$ts,$ts) }
  $hands[$h[0]] = $frS
  Save ([Px]::Strip($frS)) "T_UI_ClockHand$($h[0])"
  "HAND $($h[0]) side/clock = $([Math]::Round($side/$S,4))"
}

# ---------- flecha de la meta: triangulo girado para apuntar a +X, en un cuadro 2,5 veces el reloj centrado en el reloj ----------
$tb = Box 930 1100 1290 1360
$tw = $tb[2]-$tb[0]; $th = $tb[3]-$tb[1]
$tri = Frames $tb[0] $tb[1] $tw $th $true
$C = [int][Math]::Round(2.5*$S)
$len = $th                                   # tras girar, la altura del triangulo es su largo en X
$cxTri = $C/2.0 + $S/2.0 + $len/2.0 - 4      # la base toca el borde del reloj
$ptr = $tri | % { [Px]::Place($_, $C, $C, $cxTri, $C/2.0, -90) }
$PT = [int][Math]::Round($C*$sc)
$ptrS = $ptr | % { [Px]::Scale($_,$PT,$PT) }
Save ([Px]::Strip($ptrS)) 'T_UI_ClockPointer'

# ---------- reloj fijo para los menus (frame 1, agujas a las 12) ----------
$comp = $faceS[0]
foreach ($n in 'Short','Long') { $hb=$hands[$n][0]; $comp = [Px]::Over($comp, [Px]::Place($hb,$T,$T,$T/2.0,$T/2.0,0)) }
Save $comp 'T_UI_GoalClock'

# ---------- cursor: mano y mano pulsando (frame 1), mismo lienzo ----------
$hb1 = Box 330 240 570 545; $hb2 = Box 660 250 910 545
$w = [Math]::Max($hb1[2]-$hb1[0],$hb2[2]-$hb2[0]); $h = [Math]::Max($hb1[3]-$hb1[1],$hb2[3]-$hb2[1])
$CH = 128; $cw=[int][Math]::Round($w*$CH/$h)
# la mano pulsando se alinea con la normal por la punta del dedo (frame 2: el que tiene las rayitas)
$t1 = [Px]::Tip($L[0], $hb1, 0.2, 0.6); $t2 = [Px]::Tip($L[1], $hb2, 0.3, 0.7)
$cx0 = $hb1[0] + ($t2[0]-$t1[0]); $cy0 = $hb1[1] + ($t2[1]-$t1[1])
$pad = 30; $w += 2*$pad; $h += 2*$pad; $cw=[int][Math]::Round($w*$CH/$h)
$hand  = Frames ($hb1[0]-$pad) ($hb1[1]-$pad) $w $h $true
$click = Frames ($cx0-$pad) ($cy0-$pad) $w $h $true
"TIP hand=($($t1[0]-$hb1[0]+$pad),$($t1[1]-$hb1[1]+$pad)) of ${w}x$h"
Save ([Px]::Scale($hand[0],$cw,$CH)) 'T_UI_Cursor_Hand'
Save ([Px]::Scale($click[1],$cw,$CH)) 'T_UI_Cursor_HandClick'
"CLOCK S=$S  pointer canvas=$C (2.5x)"
