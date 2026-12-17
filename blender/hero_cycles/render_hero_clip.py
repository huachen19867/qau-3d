import argparse,subprocess,sys
sys.dont_write_bytecode=True
from render_lookdev import ROOT,launch
import imageio_ffmpeg

def main():
 parser=argparse.ArgumentParser();parser.add_argument('--samples',type=int,default=48);parser.add_argument('--music-start',type=float,default=13);args=parser.parse_args()
 if args.samples<1 or not 0<=args.music_start<=47:parser.error('Invalid samples or music offset')
 launch(args.samples,True)
 output=ROOT/'out';output.mkdir(exist_ok=True);target=output/'青农大-实景精华8秒.mp4';temp=target.with_suffix('.partial.mp4')
 subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-y','-framerate','24','-start_number','1','-i',str(ROOT/'frames'/str(args.samples)/'%04d.jpg'),'-ss',str(args.music_start),'-i',str(ROOT.parent/'film/assets/一叶青农.wav'),'-t','8','-af','afade=t=in:d=0.25,afade=t=out:st=7.35:d=0.65','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart',str(temp)],check=True);temp.replace(target)
if __name__=='__main__':main()
