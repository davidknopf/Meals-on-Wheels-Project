from tkinter import *
from tkinter import ttk
from tkinter.ttk import Style
from tkinter import messagebox
import matplotlib
matplotlib.use("TkAgg")
#from matplotlib.backends.backend_qt4agg import NavigationToolbar2QT
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg, NavigationToolbar2Tk)
from matplotlib.backend_bases import key_press_handler
from matplotlib.figure import Figure
import numpy as np

#default variables
program_fees=611192
individuals=175558
foundations_and_corporations=85239
government=25241
events=17771
united_ways=12448
investments=4076
rentals=64500
possible_grants=189166
intial_other_rev=23170
cont_other_rev=0

meals=485232
staff=443071.60
administration=125368
fundraising=48958
equipment=261598.80
utilities=9729.65
services=8940
cont_other_exp=0
initial_other_exp=0
building_mortage=25000
green_house=15000
loan_int_rate=0.03
monthly_pay=10750.60
#will later change to getting from text file
rev_data=[intial_other_rev, program_fees, individuals, foundations_and_corporations, government, events, united_ways, investments, rentals, possible_grants, cont_other_rev]
exp_data=[initial_other_exp, green_house, equipment, meals, staff, administration, fundraising, utilities, services, cont_other_exp, building_mortage, loan_int_rate]

window = Tk()

window.title("Meals on Wheels data")
sizex = 780
sizey = 600
posx  = 100
posy  = 100
window.wm_geometry("%dx%d+%d+%d" % (sizex, sizey, posx, posy))
#window.geometry('720x640')

root = ttk.Notebook(window)

#color changes for different object
dark_color='#023952'
teal_color='#10b7c4'
green_color='#aacf39'
Style().configure("TFrame", background=dark_color);
Style().configure("TCanvas", background=dark_color);
Style().configure("TButton", foreground=dark_color, background=teal_color);
Style().configure("TLabel", foreground=green_color, background=dark_color);
Style().map("TNotebook.Tab", background=[("selected", teal_color)], foreground=[("selected", teal_color)]);
Style().configure("TNotebook.Tab", background=green_color, foreground=green_color);

def add_label(page, r, c, txt,px=0,py=0, f=("Helvetica", 12)):
    newlbl=ttk.Label(page, text=txt, font=f)
    newlbl.grid(row=r, column=c, padx=px, pady=py)
def add_button(page, r, c, txt,px=0,py=0):
    newbtn=ttk.Button(page, text=txt)
    newbtn.grid(row=r, column=c,padx=px,pady=py)
def scroll_function(event):
    scroll_canvas.configure(scrollregion=scroll_canvas.bbox("all"),width=200,height=200)
#def scroll_function2(event):
#    scroll_canvas2.configure(scrollregion=scroll_canvas2.bbox("all"),width=200,height=200)


#about_page_page variables page
title_page = ttk.Frame(root)#tab itself

root.add(title_page, text='Home Page')#add tab to control panel
    #vars
title_image = PhotoImage(file = "ProjectionProject\mow_logo.png")#r"C:\Users\smcro\Downloads\school\esu\math modelling\MOW\GUI\mow_logo.png")
titleBtn=ttk.Button(title_page, image=title_image)
titleBtn.grid(row=0,column=0, padx=15, pady=15)
add_label(page=title_page, r=1, c=0, txt="Projection Program", f=("Helvetica", 16))

#instruction page
instruction_page=ttk.Frame(root)
root.add(instruction_page, text='Instructions')
add_label(page=instruction_page, r=0,c=0 ,txt= "Overview \n\nThis program is meant to allow users to adjust numbers of the revenue and expenses. This information \nwill then be used to create three graphs. One showing the initial year's total revenue versus expenses. \nThe secound, showing the overall revenue of the Meals on wheels over the following years. With a final \ngraph showing a 15 year projection of revinue. If the dollar amounts are too large they will be \nabbreviated with scientific notation.\n \n \nInstructions:\n \nEach label has a corresponding field for you to enter a value. Within the feil enter a number without any \nsymbols other decimals(no $ or ,). Input all expenses as a positive number\n \nFor example a $12,394.30 expense one should put 12394.30 into the corresponding field \n\nThe following fields are an initial value and won't be calculated in the costs or profit of following years:\n*Equipment \n*Greenhouse\n*Other Initial Expenses\n*Other Initial Revenue\n\nSave the data at the bottom of the page before viewing the graphs\nThe reset button resets the values to the values found in the excel model.")


#data_entry_page 
data_entry_page = ttk.Frame(root)#tab itself

root.add(data_entry_page, text='Data Entry')#add tab to control panel
    #vars
scroll_canvas=Canvas(data_entry_page)
scroll_canvas.pack(expand = True, fill = "both")
scroll_frame=ttk.Frame(scroll_canvas)
scroll_frame.pack(expand = True, fill = "both")
myscrollbar=Scrollbar(data_entry_page,orient="vertical",command=scroll_canvas.yview)
scroll_canvas.configure(yscrollcommand=myscrollbar.set)

myscrollbar.pack(side="right",fill="y")
scroll_canvas.pack(side="left")
scroll_canvas.create_window((0,0),window=scroll_frame,anchor='nw')
scroll_frame.bind("<Configure>",scroll_function)

#lables Revenue
add_label(scroll_frame, txt="Revenue Variables", px=15, py=15, r=0, c=1)
add_label(scroll_frame, txt='Program Fees:', px=15, py=15, r=1, c=0)
add_label(scroll_frame, txt='Individuals:', px=15, py=15, r=2, c=0)
add_label(scroll_frame, txt='Foundations & Corporations:', px=15, py=15, r=3, c=0)
add_label(scroll_frame, txt='Government:', px=15, py=15, r=4, c=0)
add_label(scroll_frame, txt='Events:', px=15, py=15, r=5, c=0)
add_label(scroll_frame, txt='United Ways:', px=15, py=15, r=6, c=0)
add_label(scroll_frame, txt='Investments:', px=15, py=15, r=7, c=0)
add_label(scroll_frame, txt='Rentals:', px=15, py=15, r=8, c=0)
add_label(scroll_frame, txt='Possible Grants:', px=15, py=15, r=9, c=0)
add_label(scroll_frame, txt='*Inital Other:', px=15, py=15, r=12, c=0)
add_label(scroll_frame, txt='Continuous Other:', px=15, py=15, r=13, c=0)
#lables Expenses
add_label(scroll_frame, txt="Expenses Variables", px=15, py=15, r=0, c=3)
add_label(scroll_frame, txt='Administration:', px=15, py=15, r=1, c=3)
add_label(scroll_frame, txt='Meals:', px=15, py=15, r=2, c=3)
add_label(scroll_frame, txt='Staff:', px=15, py=15, r=3, c=3)
add_label(scroll_frame, txt='Fundraising:', px=15, py=15, r=4, c=3)
add_label(scroll_frame, txt='*Equipment:', px=15, py=15, r=5, c=3)
add_label(scroll_frame, txt='Utilities:', px=15, py=15, r=6, c=3)
add_label(scroll_frame, txt='Services:', px=15, py=15, r=7, c=3)
add_label(scroll_frame, txt='Building Mortage:', px=15, py=15, r=8, c=3)
add_label(scroll_frame, txt='*Greenhouse:', px=15, py=15, r=9, c=3)
add_label(scroll_frame, txt='*Inital Other:', px=15, py=15, r=12, c=3)
add_label(scroll_frame, txt='Continuous Other:', px=15, py=15, r=13, c=3)
add_label(scroll_frame, txt='Loan Interest Rate(dec):', px=15, py=15, r=15, c=3)


#box rev
program_fees_entry = ttk.Entry(scroll_frame)
program_fees_entry.grid(row=1, column=1, padx=15, pady=15)
individuals_entry = ttk.Entry(scroll_frame)
individuals_entry.grid(row=2, column=1, padx=15, pady=15)
f_c_entry = ttk.Entry(scroll_frame)
f_c_entry.grid(row=3, column=1, padx=15, pady=15)
gov_entry = ttk.Entry(scroll_frame)
gov_entry.grid(row=4, column=1, padx=15, pady=15)
events_entry = ttk.Entry(scroll_frame)
events_entry.grid(row=5, column=1, padx=15, pady=15)
u_w_entry = ttk.Entry(scroll_frame)
u_w_entry.grid(row=6, column=1, padx=15, pady=15)
investments_entry = ttk.Entry(scroll_frame)
investments_entry.grid(row=7, column=1, padx=15, pady=15)
rentals_entry = ttk.Entry(scroll_frame)
rentals_entry.grid(row=8, column=1, padx=15, pady=15)
grants_entry = ttk.Entry(scroll_frame)
grants_entry.grid(row=9, column=1, padx=15, pady=15)
initial_other_rev_entry = ttk.Entry(scroll_frame)
initial_other_rev_entry.grid(row=12, column=1, padx=15, pady=15)
cont_other_rev_entry = ttk.Entry(scroll_frame)
cont_other_rev_entry.grid(row=13, column=1, padx=15, pady=15)


#box expenses
admin_entry = ttk.Entry(scroll_frame)
admin_entry.grid(row=1, column=4, padx=15, pady=15)
meals_entry = ttk.Entry(scroll_frame)
meals_entry.grid(row=2, column=4, padx=15, pady=15)
staff_entry = ttk.Entry(scroll_frame)
staff_entry.grid(row=3, column=4, padx=15, pady=15)
fundraising_entry = ttk.Entry(scroll_frame)
fundraising_entry.grid(row=4, column=4, padx=15, pady=15)
equipment_entry = ttk.Entry(scroll_frame)
equipment_entry.grid(row=5, column=4, padx=15, pady=15)
utilities_entry = ttk.Entry(scroll_frame)
utilities_entry.grid(row=6, column=4, padx=15, pady=15)
services_entry = ttk.Entry(scroll_frame)
services_entry.grid(row=7, column=4, padx=15, pady=15)
b_m_entry = ttk.Entry(scroll_frame)
b_m_entry.grid(row=8, column=4, padx=15, pady=15)
greenhouse_entry = ttk.Entry(scroll_frame)
greenhouse_entry.grid(row=9, column=4, padx=15, pady=15)
initial_other_exp_entry = ttk.Entry(scroll_frame)
initial_other_exp_entry.grid(row=12, column=4, padx=15, pady=15)
cont_other_exp_entry = ttk.Entry(scroll_frame)
cont_other_exp_entry.grid(row=13, column=4, padx=15, pady=15)
loan_int_rate_entry = ttk.Entry(scroll_frame)
loan_int_rate_entry.grid(row=15, column=4, padx=15, pady=15)

def instantiate():
	program_fees_entry.delete(0,END)
	program_fees_entry.insert(0,program_fees)
	individuals_entry.delete(0,END)
	individuals_entry.insert(0,individuals)
	f_c_entry.delete(0,END)
	f_c_entry.insert(0,foundations_and_corporations)
	gov_entry.delete(0,END)
	gov_entry.insert(0,government)
	events_entry.delete(0,END)
	events_entry.insert(0,events)
	u_w_entry.delete(0,END)
	u_w_entry.insert(0,united_ways)
	investments_entry.delete(0,END)
	investments_entry.insert(0,investments)
	rentals_entry.delete(0,END)
	rentals_entry.insert(0,rentals)
	grants_entry.delete(0,END)
	grants_entry.insert(0,possible_grants)
	initial_other_rev_entry.delete(0,END)
	initial_other_rev_entry.insert(0,intial_other_rev)
	cont_other_rev_entry.delete(0,END)
	cont_other_rev_entry.insert(0,cont_other_rev)
	admin_entry.delete(0,END)
	admin_entry.insert(0,administration)
	meals_entry.delete(0,END)
	meals_entry.insert(0,meals)
	staff_entry.delete(0,END)
	staff_entry.insert(0,staff)
	fundraising_entry.delete(0,END)
	fundraising_entry.insert(0,fundraising)
	equipment_entry.delete(0,END)
	equipment_entry.insert(0,equipment)
	utilities_entry.delete(0,END)
	utilities_entry.insert(0,utilities)
	services_entry.delete(0,END)
	services_entry.insert(0,services)
	b_m_entry.delete(0,END)
	b_m_entry.insert(0,building_mortage)
	greenhouse_entry.delete(0,END)
	greenhouse_entry.insert(0,green_house)
	initial_other_exp_entry.delete(0,END)
	initial_other_exp_entry.insert(0,initial_other_exp)
	cont_other_exp_entry.delete(0,END)
	cont_other_exp_entry.insert(0,cont_other_exp)
	loan_int_rate_entry.delete(0,END)
	loan_int_rate_entry.insert(0, loan_int_rate)
instantiate()
def process():
	add_graph1()
	add_graph2()
	add_graph3()

processBtn = ttk.Button(scroll_frame, text="Save", command=process)
processBtn.grid(row=16, column=3, padx=15, pady=15)
resetBtn = ttk.Button(scroll_frame, text="Reset", command=instantiate)
resetBtn.grid(row=16, column=1, padx=15, pady=15)


		
rev_boxes=[initial_other_rev_entry, program_fees_entry, individuals_entry, f_c_entry, gov_entry, events_entry, 
	u_w_entry, investments_entry, rentals_entry, grants_entry, cont_other_rev_entry]
exp_boxes=[initial_other_exp_entry, greenhouse_entry, equipment_entry, meals_entry, staff_entry, admin_entry, fundraising_entry, 
	utilities_entry, services_entry, cont_other_exp_entry, b_m_entry, loan_int_rate_entry]
def check_get_box_data():###############remember to take box data in order of data points
	rev_box_vals=[]
	exp_box_vals=[]
	for b in rev_boxes:
		try:
			#get value from box
			v=b.get()
			v=float(v)
			rev_box_vals.append(v)
		except:
			messagebox.showinfo('Error in entry boxes', 'Please check all data entry boxes for invalid characters')
			#make popup for error, say to check all the entry boxes for non number characters
			break
	for b in exp_boxes:
		try:
			v=b.get()
			v=float(v)
			exp_box_vals.append(v)
		except:
			messagebox.showinfo('Error in entry boxes', 'Please check all data entry boxes for invalid characters')
			break
	return rev_box_vals, exp_box_vals
#graph viewing page
def get_graph1_data(default=False):
	#change to be for next years bar graph
	return rev_data,exp_data
graph3rev=0
graph3exp=0
def get_graph2_data(graph3ch=False):
	if graph3ch:
		rev_data, exp_data = check_get_box_data()
		prof=sum(rev_data[1:])
		expe=sum(exp_data[3:-1])
		return prof, expe
	rev_data, exp_data=check_get_box_data()
	profits=[]
	profits.append(sum(rev_data)-sum(exp_data[:-1]))
	for i in list(range(15)):
		if profits[i]<0:#if less than zero interest rate is needed as multiplier
			profits.append(sum(rev_data[1:]) - sum(exp_data[3:-1]) + profits[i] +profits[i]*exp_data[-1])
		else:
			profits.append(sum(rev_data[1:]) - sum(exp_data[3:-1]) + profits[i])
	
	return profits #in order to get x for profits do np.arange(list(range(len(profits))))


graph_page = ttk.Frame(root) #tab itself
root.add(graph_page, text='Year 1 Projecection')#add tab to control panel
    #vars
add_label(page=graph_page, txt='Year 1 Profits Projection', r=0, c=0)

#######               MAKE SCROLLABLE             ##################


#########make another graph for ear two revenue vs expenses vs profits (bar graph)
def add_graph1(d=False):
	graph1names=('Revenue', 'Expenses', 'Difference')
	graph1x=np.arange(len(graph1names))
	graph1names=('','', 'Revenue', '', 'Expenses', '', 'Difference')
	rev,exp = check_get_box_data()
	graph1val=[sum(rev), -sum(exp[:-1]), sum(rev)-sum(exp[:-1])]

	fig1 = Figure(figsize=(7, 4), dpi=100)
	graph1_frame=ttk.Frame(graph_page)
	graph1_frame.grid(row=2,column=0)
	graph1=fig1.add_subplot(111)
	graph1.bar(graph1x, graph1val, align='center', alpha=0.5)
	graph1.set_ylabel("Dollars")
	graph1.axhline(y=0, color='r', linestyle='-')
	graph1.set_xticklabels(graph1names, fontdict=None, minor=False)
	graph1.get_children()[0].set_color(green_color)
	graph1.get_children()[1].set_color('red')
	graph1.get_children()[2].set_color('blue')
		
	graph1.spines['top'].set_color('black')
	graph1.spines['bottom'].set_color('black')
	graph1.spines['left'].set_color('black')
	#print(graph1.label_outer())
	#below needed before any other graph is made in order for screen to update
	canvas = FigureCanvasTkAgg(fig1, master=graph_page)  # A tk.DrawingArea.
	canvas.draw()
	canvas.get_tk_widget().grid(column=0,row=0)#pack({'side':'top', 'fill':'both', 'expand':1})#side=graph_page., fill=ttk.BOTH, expand=1)

	toolbar = NavigationToolbar2Tk(canvas, graph1_frame)
	toolbar.update()
	canvas.get_tk_widget().grid(column=0,row=1) #sets toolbar location, next spot will be c=0, r=2



	def graph1_toolbar(event):
		print("you pressed {}".format(event.key))
		key_press_handler(event, canvas, toolbar)

	canvas.mpl_connect("key_press_event", graph1_toolbar)
add_graph1(d=True)


#graph3 is actually graph 2 but im too lazy to rename them and i need the bar graphs before the scatter plot on the tabs
graph3_page = ttk.Frame(root) #tab itself
root.add(graph3_page, text='Year 2+ Projection')#add tab to control panel
    #vars
add_label(page=graph3_page, txt='Year 2+ Profits Projection', r=0, c=0)
def add_graph3():
	graph3names=('Revenue', 'Expenses', 'Difference')
	graph3x=np.arange(len(graph3names))
	graph3names=('','', 'Revenue ', '', 'Expenses', '', 'Difference')
	graph3rev,graph3exp=get_graph2_data(graph3ch=True)

	graph3val=[graph3rev, -graph3exp, graph3rev-graph3exp]

	fig3 = Figure(figsize=(7, 4), dpi=100)
	graph3_frame=ttk.Frame(graph_page)
	graph3_frame.grid(row=2,column=0)
	graph3=fig3.add_subplot(111)
	graph3.bar(graph3x, graph3val, align='center', alpha=0.5)
	graph3.set_ylabel("Dollars")
	graph3.axhline(y=0, color='r', linestyle='-')
	graph3.set_xticklabels(graph3names, fontdict=None, minor=False)
	graph3.get_children()[0].set_color(green_color)
	graph3.get_children()[1].set_color('red')
	graph3.get_children()[2].set_color('blue')
		
	graph3.spines['top'].set_color('black')
	graph3.spines['bottom'].set_color('black')
	graph3.spines['left'].set_color('black')
	#below needed before any other graph is made in order for screen to update
	canvas3 = FigureCanvasTkAgg(fig3, master=graph3_page)  # A tk.DrawingArea.
	canvas3.draw()
	canvas3.get_tk_widget().grid(column=0,row=0)#pack({'side':'top', 'fill':'both', 'expand':1})#side=graph_page., fill=ttk.BOTH, expand=1)

	toolbar3 = NavigationToolbar2Tk(canvas3, graph3_frame)
	toolbar3.update()
	canvas3.get_tk_widget().grid(column=0,row=1) #sets toolbar location, next spot will be c=0, r=2



	def graph3_toolbar(event):
		print("you pressed {}".format(event.key))
		key_press_handler(event, canvas3, toolbar3)

	canvas3.mpl_connect("key_press_event", graph3_toolbar)
add_graph3()



#second graph page
graph2_page = ttk.Frame(root) #tab itself
root.add(graph2_page, text='Profits Over Time Graph')#add tab to control panel
    #vars
add_label(page=graph2_page, txt='Profits Over Time', r=0, c=0)


def add_graph2():
	graph2y=get_graph2_data()
	x2=np.arange(0,16)
	X=x2.reshape((-1,1))


	fig2 = Figure(figsize=(7, 4), dpi=100)
	graph2_frame=ttk.Frame(graph2_page)
	graph2_frame.grid(row=2,column=0)
	graph2=fig2.add_subplot(111)
	graph2.scatter(X, graph2y)#gotta change graph stuff
	graph2.set_ylabel("Dollars")
	graph2.axhline(y=0, color='r', linestyle='-')
	#graph2.set_xticklabels(graph1names, fontdict=None, minor=False)

	#below needed before any other graph is made in order for screen to update
	canvas2 = FigureCanvasTkAgg(fig2, master=graph2_page)  # A tk.DrawingArea.
	canvas2.draw()
	canvas2.get_tk_widget().grid(column=0,row=0)#pack({'side':'top', 'fill':'both', 'expand':1})#side=graph_page., fill=ttk.BOTH, expand=1)

	toolbar2 = NavigationToolbar2Tk(canvas2, graph2_frame)
	toolbar2.update()
	canvas2.get_tk_widget().grid(column=0,row=1) #sets toolbar location, next spot will be c=0, r=2



	def graph2_toolbar(event):
	    print("you pressed {}".format(event.key))
	    key_press_handler(event, canvas2, toolbar2)

	canvas2.mpl_connect("key_press_event", graph2_toolbar)

add_graph2()


#initialize GUI
root.pack(expand=1, fill='both')
window.mainloop()