// Compile each WebGL program only as its panel approaches the viewport.
const spectrumObserver=new IntersectionObserver((entries,observer)=>{
  for(const entry of entries){
    if(!entry.isIntersecting)continue
    observer.unobserve(entry.target)
    initSpectrum(entry.target)
  }
},{rootMargin:'600px 0px'})
document.querySelectorAll('.sky canvas,.aurora').forEach(canvas=>spectrumObserver.observe(canvas))
function initSpectrum(canvas){
  const panel=canvas.matches('.aurora')
  const gl = canvas.getContext('webgl', {alpha:false, antialias:false})
  if (!gl) return
  const program = gl.createProgram()
  function attach(type, code) {
    const shader = gl.createShader(type)
    gl.shaderSource(shader, code)
    gl.compileShader(shader)
    if (!gl.getShaderParameter(shader, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(shader))
    gl.attachShader(program, shader)
  }
  attach(gl.VERTEX_SHADER, 'attribute vec2 pos;void main(){gl_Position=vec4(pos,0.,1.);}')
  attach(gl.FRAGMENT_SHADER, `
    precision highp float;
    uniform vec2 size, pointer;
    uniform float t,panel;
    float glow(vec2 p,vec2 scale){
      p /= scale;
      return exp(-dot(p,p));
    }
    void main(){
      vec2 uv=gl_FragCoord.xy/size;
      float aspect=size.x/size.y;
      float phone=1.-smoothstep(.85,1.3,aspect);
      vec2 center=mix(vec2(.635,.56),vec2(.59,.726),phone);
      center+=vec2(.043*sin(t*.71),.054*cos(t*.82)) + pointer*vec2(.16,.18);
      vec2 p=(uv-center)*vec2(aspect,1.)/(1.-.33*phone);
      if(panel>0.5){
        center.x=.71+.038*sin(.71*t)+pointer.x*.11;
        center.y=.56+.065*cos(.8*t)+pointer.y*.15;
        p=(uv-center)*vec2(aspect,1.)/clamp(.65*aspect,1.25,2.1);
      }
      float a=.34*sin(.65*t)+pointer.x*.82;
      p=mat2(cos(a),-sin(a),sin(a),cos(a))*p;
      float r=length(p);
      vec2 q=p+vec2(.12*sin(5.*p.y+t),.105*cos(4.*p.x-t))*smoothstep(.04,.64,r);
      vec3 col=vec3(.021,.116,.255);
      col+=vec3(.015,.47,.41)*glow(q+vec2(.55,-.24),vec2(.54,.46));
      col+=vec3(.53,.32,.018)*glow(q+vec2(.54,.53),vec2(.32,.33));
      col+=vec3(.23,.64,.50)*glow(q-vec2(.68,-.38),vec2(.54,.47));
      col+=vec3(.68,.42,.065)*glow(q-vec2(.05,.46),vec2(.15,.43));
      col+=vec3(.24,.065,.14)*glow(q-vec2(.03,.24),vec2(.085,.18));
      col+=vec3(.20,.33,.79)*glow(q+vec2(.185,.11),vec2(.285,.405));
      col+=vec3(.38,.23,.12)*glow(p+vec2(.075,-.04),vec2(.18,.24));
      col+=vec3(.25,.36,.25)*glow(p-vec2(.07,-.15),vec2(.14,.125));
      float rad=.225+.028*sin(t);
      float edge=length(p+vec2(rad-.062,.035))-rad;
      float fade=glow(p-vec2(.073,.055),vec2(.14,.178));
      col=mix(col,vec3(.043,.024,.094),.89*glow(q-vec2(.203,.115),vec2(.155,.33)));
      col+=vec3(.52,.46,.54)*fade*(1.-smoothstep(-.003,.003,edge));
      col+=vec3(.84,.59,.19)*exp(-abs(edge)*35.)*glow(p-vec2(.011,.115),vec2(.076,.074));
      float grain=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711,.005837))));
      gl_FragColor=vec4(col+(grain-.5)*.032,1.);
    }`)
  gl.linkProgram(program)
  gl.useProgram(program)
  const buffer=gl.createBuffer()
  gl.bindBuffer(gl.ARRAY_BUFFER,buffer)
  gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW)
  const pos=gl.getAttribLocation(program,'pos')
  gl.enableVertexAttribArray(pos)
  gl.vertexAttribPointer(pos,2,gl.FLOAT,false,0,0)
  gl.uniform1f(gl.getUniformLocation(program,'panel'),panel?1:0)
  const time=gl.getUniformLocation(program,'t')
  const size=gl.getUniformLocation(program,'size')
  const pointer=gl.getUniformLocation(program,'pointer')
  const motion=matchMedia('(prefers-reduced-motion: reduce)')
  let x=0,y=0,targetX=0,targetY=0,frame=0,visible=false
  function draw(now){
    x+=(targetX-x)*.055
    y+=(targetY-y)*.055
    gl.uniform2f(pointer,x,y)
    gl.uniform1f(time,motion.matches?0:now*.00037)
    gl.drawArrays(gl.TRIANGLES,0,3)
    frame=visible&&!motion.matches?requestAnimationFrame(draw):0
  }
  function refresh(){
    cancelAnimationFrame(frame)
    draw(performance.now())
  }
  new ResizeObserver(()=>{
    const scale=Math.min(devicePixelRatio,1.65,1800/canvas.clientWidth)
    canvas.width=Math.round(canvas.clientWidth*scale)
    canvas.height=Math.round(canvas.clientHeight*scale)
    gl.viewport(0,0,canvas.width,canvas.height)
    gl.uniform2f(size,canvas.width,canvas.height)
    refresh()
  }).observe(canvas)
  new IntersectionObserver(([entry])=>{
    visible=entry.isIntersecting
    refresh()
  }).observe(canvas)
  motion.addEventListener('change',refresh)
  const hero=canvas.closest('#home,.freelance,.contact-top,.zip')
  function move(e){
    const rect=canvas.getBoundingClientRect()
    targetX=(e.clientX-rect.left)/rect.width-.5
    targetY=.5-(e.clientY-rect.top)/rect.height
  }
  hero.addEventListener('pointermove',move)
  hero.addEventListener('pointerdown',move)
  hero.addEventListener('pointerleave',()=>{targetX=targetY=0})
}
