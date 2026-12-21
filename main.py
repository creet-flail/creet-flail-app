from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput as TI
from kivy.uix.boxlayout import BoxLayout as BL
from kivy.uix.relativelayout import RelativeLayout as RL
from kivy.uix.scrollview import ScrollView
from kivy.uix.image import Image
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.core.image import Image as CoreImage
from kivy.graphics import Color,RoundedRectangle,Line
from kivy.clock import Clock
from kivy.animation import Animation
import webbrowser
import re
from urllib.parse import quote
from datetime import datetime
Window.fullscreen=True
Window.borderless=True
Window.clearcolor=(.93,.96,1,1)
NAVY=(.09,.24,.62,1)
ROYAL=(.09,.24,.62,1)
GOLD=(1,.80,.15,1)
GREY=(.93,.96,1,1)
BLACK=(.08,.12,.28,1)
SOFT=(.78,.85,1,1)
LIGHT=(.85,.90,1,1)
S=[("Wash & Fold","R55/kg",55,5,"washfold.jpg"),("Wash & Iron","R65/kg",65,5,"washiron.jpg"),("Iron Only","R40/kg",40,5,"iron.jpg"),("PPE Wash","R65",65,2,"ppe.jpg"),("Double Duvet","R350",350,1,"doubleduvet.jpg"),("King Duvet","R450",450,1,"kingduvet.jpg")]
POP=[("Standard Wash Bag","5kg - 24-48 hrs",275,"washfold.jpg"),("Express Service","Same Day - Premium",325,"washiron.jpg"),("King Duvet","Premium Care",450,"kingduvet.jpg")]
FLOW=[("1 - Drop-Off","Greet, check items, note stains, issue receipt / tag.","slide1.jpg"),("2 - Weigh & Price","Weigh in kg, confirm price & service type, tag & sort.","slide2.jpg"),("3 - Sort + Wash","Sort by colour/fabric, 2x Twin Tub, wash + spin.","slide3.jpg"),("4 - Hang + Dry","Shake, hang, Sun Dry / Heater / Fan Dry, check dry.","slide4.jpg"),("5 - Iron + Fold","Correct heat, iron neatly, fold, pair socks, QC check.","slide5.jpg"),("6 - Pack + Tag","Count vs tag, pack, final tag, notify WhatsApp/SMS.","slide6.jpg"),("7 - Dispatch","Verify name + receipt, check payment, sign out.","slide7.jpg")]
STATUS=["Received","Weighing","Washing","Drying","Ironing","Packed","Ready for Collection"]
IMGS={}
IMGS["Wash & Fold"]="washfold.jpg"
IMGS["Wash & Iron"]="washiron.jpg"
IMGS["Iron Only"]="iron.jpg"
IMGS["PPE Wash"]="ppe.jpg"
IMGS["Double Duvet"]="doubleduvet.jpg"
IMGS["King Duvet"]="kingduvet.jpg"
IMGS["Standard Wash Bag"]="washfold.jpg"
IMGS["Express Service"]="washiron.jpg"
CALC=[("Wash & Fold",55),("Wash & Iron",65),("Iron Only",40),("PPE Wash",65),("Duvet",350)]
class Tile(ButtonBehavior,Image):pass
class ClickRow(ButtonBehavior,BL):pass
class CreetApp(App):
 def bg(self,w,c):
  with w.canvas.before:
   Color(*c);r=RoundedRectangle(pos=w.pos,size=w.size,radius=[18])
  w.bind(pos=lambda i,v:setattr(r,"pos",v),size=lambda i,v:setattr(r,"size",v));return w
 def border(self,w):
  with w.canvas.after:
   Color(*SOFT);ln=Line(rounded_rectangle=(w.x+1,w.y+1,w.width-2,w.height-2,18),width=1.5)
  w.bind(pos=lambda i,v:setattr(ln,"rounded_rectangle",(v[0]+1,v[1]+1,w.width-2,w.height-2,18)),size=lambda i,v:setattr(ln,"rounded_rectangle",(w.x+1,w.y+1,v[0]-2,v[1]-2,18)));return w
 def lab(self,t,fs=13,c=BLACK,bold=False,h=24):
  l=Label(text=t,font_size=fs,color=c,bold=bold,size_hint_y=None,height=h,halign="left",valign="middle")
  l.bind(size=lambda i,v:setattr(i,"text_size",v));return l
 def clab(self,t,fs=13,c=BLACK,bold=False,h=24):
  l=Label(text=t,font_size=fs,color=c,bold=bold,size_hint_y=None,height=h,halign="center",valign="middle")
  l.bind(size=lambda i,v:setattr(i,"text_size",v));return l
 def now_str(self):
  n=datetime.now();return str(n.hour).zfill(2)+":"+str(n.minute).zfill(2)+":"+str(n.second).zfill(2)
 def build(self):
  self.total=0;self.lines="";self.cart={};self.orders=[];self.order_no=100;self.vip="";self.calc_rate=55;self.calc_name="Wash & Fold";self.calc_vip=False;self.calc_first=False;self.qty_labels={}
  self.msg_count=0;self.msg_time=datetime.now();self.firewall_log=[]
  self.cust_name_v="";self.cust_cell_v="";self.cust_loc_v="";self.cust_open=False
  main=BL(orientation="vertical",spacing=0,size_hint=(1,1))
  header=BL(orientation="vertical",size_hint_y=None,height=300,padding=[14,10,14,8],spacing=6)
  with header.canvas.before:
   Color(*ROYAL);hr=RoundedRectangle(pos=header.pos,size=header.size,radius=[0,0,18,18])
  header.bind(pos=lambda i,v:setattr(hr,"pos",v),size=lambda i,v:setattr(hr,"size",v))
  logoframe=self.bg(BL(size_hint_y=None,height=220,padding=8),(1,1,1,1))
  self.border(logoframe)
  logo=Image(source="logo.jpg",allow_stretch=True,keep_ratio=True)
  logoframe.add_widget(logo);header.add_widget(logoframe)
  hrow=BL(size_hint_y=None,height=52,spacing=8)
  hrow.add_widget(self.lab("Creet & Flail Laundry",28,(1,1,1,1),True,48))
  pill=self.bg(Label(text="PREMIUM",font_size=18,bold=True,color=ROYAL,size_hint=(None,None),width=118,height=44),(1,1,1,1))
  hrow.add_widget(pill);header.add_widget(hrow)
  div=self.bg(BL(size_hint_y=None,height=3),GOLD);header.add_widget(div)
  main.add_widget(header)
  root=BL(orientation="vertical",padding=[14,10,14,10],spacing=12,size_hint_y=None,height=2850)
  self.cust_box=self.bg(BL(orientation="vertical",padding=12,spacing=8,size_hint_y=None,height=72),(1,1,1,1))
  self.border(self.cust_box)
  self.cust_head=Button(text="👤  Customer Details  ▼",background_color=ROYAL,background_normal="",bold=True,font_size=26,color=(1,1,1,1),size_hint_y=None,height=68)
  self.cust_head.bind(on_press=self.toggle_cust);self.cust_box.add_widget(self.cust_head)
  self.cust_body=BL(orientation="vertical",spacing=8,size_hint_y=None,height=0,opacity=0)
  self.cust_name=TI(hint_text="Name & Surname",multiline=False,size_hint_y=None,height=68,font_size=22,padding=[14,16],background_color=GREY)
  self.cust_body.add_widget(self.cust_name)
  self.cust_cell=TI(hint_text="Cell Number e.g. 068 192 0217",multiline=False,size_hint_y=None,height=68,font_size=22,padding=[14,16],background_color=GREY,input_filter="int")
  self.cust_body.add_widget(self.cust_cell)
  self.cust_loc=TI(hint_text="Location / Street Address",multiline=False,size_hint_y=None,height=68,font_size=22,padding=[14,16],background_color=GREY)
  self.cust_body.add_widget(self.cust_loc)
  crow=BL(size_hint_y=None,height=72,spacing=8)
  save=Button(text="Save Details",background_color=ROYAL,background_normal="",bold=True,font_size=22,color=(1,1,1,1))
  save.bind(on_press=self.save_cust);crow.add_widget(save)
  maps=Button(text="📍 Google Directions",background_color=GOLD,background_normal="",bold=True,font_size=22,color=ROYAL)
  maps.bind(on_press=self.open_maps);crow.add_widget(maps)
  self.cust_body.add_widget(crow)
  self.cust_out=self.lab("Not saved yet - fill in for Collection / Delivery",20,(.3,.45,.85,1),True,36)
  self.cust_body.add_widget(self.cust_out)
  self.cust_box.add_widget(self.cust_body)
  root.add_widget(self.cust_box)
  titles=BL(orientation="vertical",size_hint_y=None,height=96,spacing=2)
  titles.add_widget(self.lab("Good Morning,",20,(.25,.35,.75,1),True,34))
  titles.add_widget(self.lab("Fresh • Clean • Folded",26,ROYAL,True,48))
  root.add_widget(titles)
  Clock.schedule_interval(self.tick,1)
  root.add_widget(TI(hint_text="What do you need washed?",multiline=False,size_hint_y=None,height=82,background_color=(1,1,1,1),font_size=26,padding=[20,22]))
  vipbar=self.bg(BL(size_hint_y=None,height=84,spacing=10,padding=[16,10]),ROYAL)
  vipbar.add_widget(self.lab("👑  VIP Membership",28,(1,1,1,1),True,56))
  self.vipbtn=Button(text="Sign In",background_color=GOLD,background_normal="",bold=True,font_size=26,color=ROYAL,size_hint=(None,None),width=170,height=64)
  self.vipbtn.bind(on_press=self.vip_popup);vipbar.add_widget(self.vipbtn);root.add_widget(vipbar)
  hero=self.bg(BL(size_hint_y=None,height=300,padding=14,spacing=8),ROYAL)
  ht=BL(orientation="vertical",size_hint_x=.32,spacing=2)
  ht.add_widget(self.lab("20% OFF",46,(1,1,1,1),True,62))
  ht.add_widget(self.lab("Your First",28,(1,1,1,1),True,44))
  ht.add_widget(self.lab("Order",28,(1,1,1,1),True,44))
  ht.add_widget(self.lab("FRESH20",24,GOLD,True,40))
  hero.add_widget(ht)
  self.hero_list=["slide1.jpg","slide2.jpg","slide3.jpg","slide4.jpg","slide5.jpg","slide6.jpg","slide7.jpg"]
  self.hero_idx=0
  self.hero_img=Image(source="slide1.jpg",allow_stretch=True,keep_ratio=False,size_hint_x=.68)
  hero.add_widget(self.hero_img)
  Clock.schedule_interval(self.next_hero,9)
  root.add_widget(hero)
  scroll=ScrollView(size_hint_y=None,height=460,do_scroll_x=True,do_scroll_y=False)
  scroll.scroll_wheel_distance=12
  scroll.scroll_distance=80
  scroll.scroll_timeout=300
  row=BL(orientation="horizontal",spacing=14,size_hint=(None,None),size=(2000,440),padding=4)
  for s in S:
   card=self.bg(BL(orientation="vertical",spacing=4,padding=12,size_hint=(None,None),size=(320,440)),(1,1,1,1))
   self.border(card)
   img=Tile(source=s[4],allow_stretch=True,keep_ratio=False,size_hint_y=None,height=210)
   img.bind(on_press=lambda b,x=s:self.add(x));card.add_widget(img)
   card.add_widget(self.lab(s[0],27,BLACK,True,48))
   card.add_widget(self.lab(s[1],27,ROYAL,True,44))
   qrow=BL(size_hint_y=None,height=72,spacing=6)
   minus=Button(text="-",background_color=LIGHT,background_normal="",bold=True,font_size=36,color=ROYAL,size_hint=(None,None),width=68,height=68)
   qlab=Label(text="0",font_size=30,bold=True,color=ROYAL,size_hint=(None,None),width=52,height=68)
   plus=Button(text="+",background_color=ROYAL,background_normal="",bold=True,font_size=36,color=(1,1,1,1),size_hint=(None,None),width=68,height=68)
   minus.bind(on_press=lambda b,x=s:self.sub_one(x));plus.bind(on_press=lambda b,x=s:self.add(x))
   self.qty_labels[s[0]]=qlab
   qrow.add_widget(minus);qrow.add_widget(qlab);qrow.add_widget(plus);card.add_widget(qrow)
   row.add_widget(card)
  scroll.add_widget(row);root.add_widget(scroll)
  prow=BL(size_hint_y=None,height=48)
  prow.add_widget(self.lab("Popular Wash Bag",30,BLACK,True,48))
  prow.add_widget(self.lab("See All",24,ROYAL,True,44));root.add_widget(prow)
  for name,sub,price,imgf in POP:
   r=self.bg(BL(size_hint_y=None,height=170,spacing=10,padding=14),(1,1,1,1))
   self.border(r)
   r.add_widget(Image(source=imgf,allow_stretch=True,keep_ratio=False,size_hint=(None,None),width=160,height=142))
   mid=BL(orientation="vertical",spacing=4)
   mid.add_widget(self.lab(name,29,BLACK,True,54))
   mid.add_widget(self.lab(sub,23,(.3,.45,.85,1),True,42));r.add_widget(mid)
   pcol=BL(orientation="vertical",size_hint=(None,None),width=140,spacing=4)
   pcol.add_widget(self.lab("R"+str(price),30,ROYAL,True,44))
   prow2=BL(size_hint_y=None,height=62,spacing=4)
   m2=Button(text="-",background_color=LIGHT,background_normal="",bold=True,font_size=32,color=ROYAL,size_hint=(None,None),width=58,height=58)
   q2=Label(text="0",font_size=28,bold=True,color=ROYAL,size_hint=(None,None),width=36,height=58)
   p2=Button(text="+",background_color=ROYAL,background_normal="",bold=True,font_size=32,color=(1,1,1,1),size_hint=(None,None),width=58,height=58)
   m2.bind(on_press=lambda b,n=name,pr=price:self.sub_pop(n,pr));p2.bind(on_press=lambda b,n=name,pr=price:self.add_pop(n,pr))
   self.qty_labels[name]=q2
   prow2.add_widget(m2);prow2.add_widget(q2);prow2.add_widget(p2);pcol.add_widget(prow2);r.add_widget(pcol);root.add_widget(r)
  brow=BL(size_hint_y=None,height=92)
  brow.add_widget(Label(size_hint_x=1))
  chatbtn=Button(text="💬",background_color=GOLD,background_normal="",bold=True,font_size=44,color=ROYAL,size_hint=(None,None),width=92,height=92)
  chatbtn.bind(on_press=self.chat_popup);brow.add_widget(chatbtn);root.add_widget(brow)
  nav=BL(size_hint_y=None,height=78,spacing=8)
  for t,fn in [("Home",lambda b:None),("Orders",self.show_orders),("Basket",self.checkout),("VIP",self.vip_popup)]:
   b=Button(text=t,background_color=LIGHT,background_normal="",bold=True,color=ROYAL,font_size=26);b.bind(on_press=fn);nav.add_widget(b)
  root.add_widget(nav)
  self.basket=Button(text="View Basket  R0",background_color=(0,0,0,0),background_normal="",bold=True,font_size=30,size_hint_y=None,height=88,color=ROYAL)
  self.bg(self.basket,GOLD)
  self.basket.bind(on_press=self.checkout);root.add_widget(self.basket)
  outer=ScrollView(do_scroll_x=False,do_scroll_y=True,bar_width=0)
  outer.scroll_wheel_distance=12
  outer.scroll_distance=80
  outer.scroll_timeout=300
  outer.add_widget(root);main.add_widget(outer);return main
 def tick(self,dt):
  pass
 def next_hero(self,dt):
  self.hero_idx=(self.hero_idx+1)%len(self.hero_list);self.hero_img.source=self.hero_list[self.hero_idx]
 def toggle_cust(self,b):
  self.cust_open=not self.cust_open
  if self.cust_open:
   self.cust_body.height=380;self.cust_body.opacity=1;self.cust_box.height=460;self.cust_head.text="👤  Customer Details  ▲"
  else:
   self.cust_body.height=0;self.cust_body.opacity=0;self.cust_box.height=72;self.cust_head.text="👤  Customer Details  ▼"
 def save_cust(self,b):
  self.cust_name_v=self.cust_name.text.strip();self.cust_cell_v=self.cust_cell.text.strip();self.cust_loc_v=self.cust_loc.text.strip()
  if self.cust_name_v and self.cust_cell_v:
   self.cust_out.text="Saved: "+self.cust_name_v+" | "+self.cust_cell_v
  else:
   self.cust_out.text="Enter name and cell number first"
 def open_maps(self,b):
  q=self.cust_loc.text.strip() or "Pretoria"
  webbrowser.open("https://www.google.com/maps/search/?api=1&query="+quote(q))
 def refresh_basket(self):
  self.basket.text="View Basket  R"+str(self.total)
  for k,v in self.qty_labels.items():
   v.text=str(self.cart.get(k,[0,0])[0])
 def add(self,s):
  name,price=s[0],s[2]
  q=self.cart.get(name,[0,price])[0]+1;self.cart[name]=[q,price];self.total+=price;self.refresh_basket()
 def sub_one(self,s):
  name,price=s[0],s[2]
  if name in self.cart and self.cart[name][0]>0:
   self.cart[name][0]-=1;self.total-=price
   if self.cart[name][0]==0:del self.cart[name]
   self.refresh_basket()
 def add_pop(self,name,price):
  q=self.cart.get(name,[0,price])[0]+1;self.cart[name]=[q,price];self.total+=price;self.refresh_basket()
 def sub_pop(self,name,price):
  if name in self.cart and self.cart[name][0]>0:
   self.cart[name][0]-=1;self.total-=price
   if self.cart[name][0]==0:del self.cart[name]
   self.refresh_basket()
 def popup(self,title,text):
  box=BL(orientation="vertical",padding=16,spacing=12)
  box.add_widget(self.clab(text,24,BLACK,True,220))
  btn=Button(text="Close",background_color=ROYAL,background_normal="",bold=True,font_size=26,color=(1,1,1,1),size_hint_y=None,height=76)
  box.add_widget(btn)
  p=Popup(title=title,content=box,size_hint=(.92,.55))
  btn.bind(on_press=p.dismiss);p.open();return p
 def vip_popup(self,b):
  self.popup("VIP Membership","VIP: 15% off every order\nSign in at shop or WhatsApp us\n068 192 0217")
 def chat_popup(self,b):
  webbrowser.open("https://wa.me/27681920217?text="+quote("Hi Creet & Flail Laundry, I need help"))
 def show_orders(self,b):
  if not self.orders:
   self.popup("Orders","No orders yet\nAdd items to basket first")
  else:
   self.popup("Orders","\n".join(self.orders[-5:]))
 def checkout(self,b):
  if self.total==0:
   self.popup("Basket","Basket empty\nTap + on a service first");return
  lines=[]
  for k,v in self.cart.items():
   lines.append(k+" x"+str(v[0])+" = R"+str(v[0]*v[1]))
  txt="\n".join(lines)+"\n\nTotal: R"+str(self.total)
  if self.cust_name_v:
   txt+="\n"+self.cust_name_v+" | "+self.cust_cell_v+"\n"+self.cust_loc_v
  box=BL(orientation="vertical",padding=16,spacing=12)
  box.add_widget(self.clab(txt,24,BLACK,True,300))
  send=Button(text="Order on WhatsApp",background_color=GOLD,background_normal="",bold=True,font_size=26,color=ROYAL,size_hint_y=None,height=80)
  box.add_widget(send)
  close=Button(text="Close",background_color=ROYAL,background_normal="",bold=True,font_size=26,color=(1,1,1,1),size_hint_y=None,height=72)
  box.add_widget(close)
  p=Popup(title="Your Basket",content=box,size_hint=(.94,.68))
  def do_send(x):
   self.order_no+=1
   self.orders.append("Order #"+str(self.order_no)+" R"+str(self.total)+" - Received")
   webbrowser.open("https://wa.me/27681920217?text="+quote("Hi Creet & Flail, order #"+str(self.order_no)+"\n"+txt))
   p.dismiss()
  send.bind(on_press=do_send);close.bind(on_press=p.dismiss);p.open()
if __name__=="__main__":
 CreetApp().run()
