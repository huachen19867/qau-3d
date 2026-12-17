import * as T from 'three'
import {Reflector} from 'three/examples/jsm/objects/Reflector.js'

export function lakeSurface(points){
 const polygon=new T.Shape(points.map(([x,z])=>new T.Vector2(x,-z)))
 const shader={...Reflector.ReflectorShader}
 shader.vertexShader='varying vec2 lake;\n'+shader.vertexShader.replace('vUv =','lake=position.xy; vUv =')
 shader.fragmentShader='varying vec2 lake;\n'+shader.fragmentShader.replace(/vec4 base = texture2DProj[^]*?1\.0 \);/,`
  float waves=sin(lake.y*8.+sin(lake.x*1.7)+sin(lake.y*14.))+.5*sin(lake.y*25.+sin(lake.x*.5));
  vec2 p=vUv.xy/vUv.w+vec2(.0018,.0035)*waves;
  vec3 sky=texture2D(tDiffuse,p).rgb;
  float shallow=0.5+0.5*cos(lake.x*.05+lake.y*.032);
  vec3 pool=mix(vec3(.022,.218,.22),vec3(.042,.312,.285),shallow);
  vec3 finalColor=mix(pool,sky*vec3(.7,.9,1.),.43)+.007*waves;
  gl_FragColor = vec4(finalColor,1.0);`)
 const m=new Reflector(new T.ShapeGeometry(polygon),{textureWidth:1024,textureHeight:768,shader,multisample:0})
 m.position.y=.402;m.rotation.x=-Math.PI/2
 return m
}
