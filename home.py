from tkinter import*
from tkinter.messagebox import*
from tkinter.scrolledtext import*
from sqlite3 import*
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import requests
import re


def f1():
	root.withdraw()                              
	aw.deiconify()


def f2():
	aw.withdraw()
	root.deiconify()
                                            

def f3():
	root.withdraw()
	vw.deiconify()
	vw_st_data.delete(1.0,END)
	con=None
	try:
		con=connect("pk.db")
		cursor=con.cursor()                           
		sql="select * from emp order by salary DESC"     
		cursor.execute(sql)                               
		data=cursor.fetchall()                              
		info=""
		for d in data:
			info=info+"id="+str(d[0])+"name="+str(d[1])+"salary="+str(d[2])+"\n"
		vw_st_data.insert(INSERT,info)
	except Exception as e:
		showerror("Galat Kiya",e)
	finally:
		if con is not None:
			con.close()      


def f4():
	vw.withdraw()
	root.deiconify()


def f5():
	con=None
	try:
		con=connect("pk.db")
		cursor=con.cursor()
		sql="insert into emp values('%d','%s','%f')"
		if len(aw_ent_id.get())==0:
			raise Exception("ID SHOULD NOT BE EMPTY")
		id=int(aw_ent_id.get())
		if id<=0:
			raise Exception("ID SHOULD BE A POSITIVE NUMBER ONLY")  
		if len(aw_ent_name.get())==0:
			raise Exception("NAME SHOULD NOT BE EMPTY")
		name=aw_ent_name.get()
		if not bool(re.match("[A-Za-z]{2,}+$",name)):
			raise Exception("INVALID NAME")	
		try:
			if len(aw_ent_sal.get())==0:
				raise Exception("SALARY SHOULD NOT BE EMPTY")
			salary=float(aw_ent_sal.get())
			if salary<8000:
				raise Exception("SALARY SHOULD BE A MINIMUM OF 8K")
		except ValueError:
			con.rollback()
			showerror("Issue","SALARY SHOULD BE IN NUMBERS ONLY")
			return
		cursor.execute(sql%(id,name,salary))
		con.commit()
		showinfo("Success","Record created")
	except ValueError:
		con.rollback()
		showerror("Issue","INVALID ID")
		return
	except Exception as e:
		con.rollback()
		showerror("Issue",e)
		return
	finally:
		if con is not None:
			con.close()
		aw_ent_id.delete(0,END)
		aw_ent_name.delete(0,END)
		aw_ent_sal.delete(0,END)
		aw_ent_id.focus()


def f8():
	root.withdraw()
	uw.deiconify()


def f9():
	uw.withdraw()
	root.deiconify()   


def f10():
	con=None
	try:
		con=connect("pk.db")
		cursor=con.cursor()
		try:
			if len(uw_ent_id.get())==0:
				raise Exception("ID SHOULD NOT BE EMPTY")
			id=int(uw_ent_id.get())			
		except ValueError:
			con.rollback()
			showerror("Issue","INVALID ID")
			return	
		sql="update emp set name='%s',salary='%f' where id='%d'"
		if len(uw_ent_sal.get())==0:
				raise Exception("SALARY SHOULD NOT BE EMPTY")
		salary=float(uw_ent_sal.get())
		if salary<8000:
			raise Exception("SALARY SHOULD BE A MINIMUM OF 8K")
		if len(uw_ent_name.get())==0:
				raise Exception("NAME SHOULD NOT BE EMPTY")
		name=uw_ent_name.get()
		if not bool(re.match("[A-Za-z]{2,}+$",name)):
			raise Exception("INVALID NAME")
		cursor.execute(sql%(name,salary,id))
		if cursor.rowcount==1:
			con.commit()
			showinfo("Sucess","Record Updated")
		else:
			showinfo("Issue","Record does not exists")
	except ValueError:
		con.rollback()
		showerror("Issue","SALARY SHOULD BE IN NUMBERS ONLY")
		return
	except Exception as e:
		con.rollback()
		showerror("Issue",e)
		return
	finally:
		if con is not None:
			con.close()
		uw_ent_id.delete(0,END)
		uw_ent_name.delete(0,END)
		uw_ent_sal.delete(0,END)
		uw_ent_id.focus()	


def f11():
	root.withdraw()
	dw.deiconify()


def f12():
	dw.withdraw()
	root.deiconify()


def f13():
	con=None
	try:
		con=connect("pk.db")
		cursor=con.cursor()
		sql="delete from emp where id='%d'"		
		if len(dw_ent_id.get()) == 0:
			raise Exception("ID SHOULD NOT BE EMPTY")
		id=int(dw_ent_id.get())
		cursor.execute(sql%(id))
		if cursor.rowcount==1:
			con.commit()
			showinfo("Success","Record Deleted Successfully")
		else:
			showinfo("Issue","Record does not exists")
	except ValueError:
		con.rollback()
		showerror("Galat Kiya","INVALID ID")
		return
	except Exception as e:
		con.rollback()
		showerror("Galat Kiya",e)
		return
	finally:
		if con is not None:
			con.close()
		dw_ent_id.delete(0,END)
		dw_ent_id.focus()


def gc():
	# Connect to the database
	con=connect("pk.db")
	# Create a cursor object
	cursor=con.cursor()
	# Execute a SQL query
	query = 'select* from emp order by salary DESC LIMIT 5'   
	cursor.execute(query)         
	# Fetch the data               
	data = cursor.fetchall()
	# Convert the data to a pandas DataFrame
	df = pd.DataFrame(data)                    
	# Close the cursor and connection
	cursor.close()
	con.close()
	# Create a chart using the DataFrame 
	df.plot(kind='bar')
	# Extract the values you want to plot
	name=[row[1] for row in data]
	s=np.arange(len(name))
	plt.xticks(s,name)    
	plt.title("TOP 5 HIGHEST EARNING SALARIED EMPLOYEE")
	plt.ylabel("SALARY")
	plt.grid()
	plt.legend()
	plt.show()     


#rootwindow
root=Tk()
root.title("Employee Management System")
root.geometry("1000x650+170+22")
f=("Cambria",30,"bold")
bg=PhotoImage(file="img.png")
label1=Label(root,image=bg)
label1.place(x=0,y=0)
root.iconbitmap("ems.ico")


#locandtemp
fl=("Cambria",20,"bold")
lab_loc=Label(root,text="Location:",font=fl)
lab_loc.place(x=600,y=10)
lab_temp=Label(root,text="Temp:",font=fl)
lab_temp.place(x=600,y=70)
wa="https://ipinfo.io/"
res=requests.get(wa)
data=res.json()
loc=data["city"]
lab_ans=Label(root,text="",font=fl)
lab_ans.configure(text=loc)
lab_ans.place(x=740,y=10)
a1="https://api.openweathermap.org/data/2.5/weather?"
a2="q="+loc
a3="&appid="+"c6e315d09197cec231495138183954bd"
a4="&units="+"metric"
wa=a1+a2+a3+a4
res=requests.get(wa)
data=res.json()
temp=data["main"]["temp"]
lab_ans=Label(root,text="",font=fl)
lab_ans.configure(text=temp)
lab_ans.place(x=740,y=70)


#buttons
btn_add=Button(root,text="Add",font=f,width=10,bg="white",command=f1)
btn_add.place(x=20,y=120)
btn_view=Button(root,text="View",font=f,width=10,bg="white",command=f3)
btn_view.place(x=20,y=220)
btn_update=Button(root,text="Update",font=f,width=10,bg="white",command=f8)
btn_update.place(x=20,y=320)
btn_delete=Button(root,text="Delete",font=f,width=10,bg="white",command=f11)
btn_delete.place(x=20,y=420)
btn_charts=Button(root,text="Charts",font=f,width=10,bg="white",command=gc)
btn_charts.place(x=20,y=520)


#addwindow
aw=Toplevel(root)
aw.title("Add Window")
aw.geometry("1000x650+170+22")
aw_lab_id=Label(aw,text="Enter Id",font=f)
aw_ent_id=Entry(aw,font=f,bd=4)
aw_lab_name=Label(aw,text="Enter Name",font=f)
aw_ent_name=Entry(aw,font=f,bd=4)
aw_lab_sal=Label(aw,text="Enter Salary",font=f)
aw_ent_sal=Entry(aw,font=f,bd=4)
aw_btn_save=Button(aw,text="Save",font=f,command=f5)
aw_btn_back=Button(aw,text="Back",font=f,command=f2)
aw_lab_id.pack(pady=10)
aw_ent_id.pack(pady=10)
aw_lab_name.pack(pady=10)
aw_ent_name.pack(pady=10)
aw_lab_sal.pack(pady=10)
aw_ent_sal.pack(pady=10)
aw_btn_save.pack(pady=10)
aw_btn_back.pack(pady=10)
aw.withdraw()
aw.iconbitmap("ems.ico")
aw.configure(bg="DarkGoldenrod3")


#viewwindow
vw=Toplevel(root)
vw.title("View Window")
vw.geometry("1000x650+170+22")
vw_st_data=ScrolledText(vw,width=40,height=10,font=f)
vw_btn_back=Button(vw,text="Back",font=f,command=f4)
vw_st_data.pack(pady=10)
vw_btn_back.pack(pady=10)
vw.withdraw()
vw.iconbitmap("ems.ico")
vw.configure(bg="DarkGoldenrod3")


#updatewindow
uw=Toplevel(root)
uw.title("Update Window")
uw.geometry("1000x650+170+22")
uw_lab_id=Label(uw,text="Enter Id",font=f)
uw_ent_id=Entry(uw,font=f,bd=4)
uw_lab_name=Label(uw,text="Enter Name",font=f)
uw_ent_name=Entry(uw,font=f,bd=4)
uw_lab_sal=Label(uw,text="Enter Salary",font=f)
uw_ent_sal=Entry(uw,font=f,bd=4)
uw_btn_save=Button(uw,text="Save",font=f,command=f10)
uw_btn_back=Button(uw,text="Back",font=f,command=f9)
uw_lab_id.pack(pady=10)
uw_ent_id.pack(pady=10)
uw_lab_name.pack(pady=10)                            
uw_ent_name.pack(pady=10)                            
uw_lab_sal.pack(pady=10)
uw_ent_sal.pack(pady=10)
uw_btn_save.pack(pady=10)
uw_btn_back.pack(pady=10)
uw.withdraw()
uw.iconbitmap("ems.ico")
uw.configure(bg="DarkGoldenrod3")


#deletewindow
dw=Toplevel(root)
dw.title("Delete Window")
dw.geometry("1000x650+170+22")
dw_lab_id=Label(dw,text="Enter Id",font=f)
dw_ent_id=Entry(dw,font=f,bd=4)
dw_btn_save=Button(dw,text="Delete",font=f,command=f13)
dw_btn_back=Button(dw,text="Back",font=f,command=f12)
dw_lab_id.pack(pady=20)
dw_ent_id.pack(pady=10)
dw_btn_save.pack(pady=20)
dw_btn_back.pack(pady=10)
dw.withdraw()
dw.iconbitmap("ems.ico")
dw.configure(bg="DarkGoldenrod3")


#exitbox
def f6():
	answer=askyesno(title='EXIT',message='Tussi jaa rahe ro?')
	if answer:
		answer=askyesno(title='EXIT',message='Sacchi?')	
		if answer:
			root.destroy()
root.protocol("WM_DELETE_WINDOW",f6)


root.mainloop()


