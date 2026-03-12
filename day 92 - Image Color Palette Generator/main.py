from flask import Flask, render_template,  request
from flask_bootstrap import Bootstrap5
from webcolors import *
import webcolors
import base64
import pandas as pd
import matplotlib.pyplot as plt
from io import BytesIO
import extcolors
from colormap import rgb2hex

app = Flask(__name__)
app.config['SECRET_KEY'] = '8BYkEfBA6O6donzWlSihBXox7C0sKR6b'
Bootstrap5(app)

def closest_colour(requested_colour):
    min_colours = {}
    for name in webcolors.names("css3"):
        r_c, g_c, b_c = webcolors.name_to_rgb(name)
        rd = (r_c - requested_colour[0]) ** 2
        gd = (g_c - requested_colour[1]) ** 2
        bd = (b_c - requested_colour[2]) ** 2
        min_colours[(rd + gd + bd)] = name
    return min_colours[min(min_colours.keys())]

def color_to_df(input):
    colors_pre_list = str(input).replace('([(','').split(', (')[0:-1]
    df_rgb = [i.split('), ')[0] + ')' for i in colors_pre_list]
    df_percent = [i.split('), ')[1].replace(')','') for i in colors_pre_list]
    
    #convert RGB to HEX code
    df_color_up = [rgb2hex(int(i.split(", ")[0].replace("(","")),
                          int(i.split(", ")[1]),
                          int(i.split(", ")[2].replace(")",""))) for i in df_rgb]
    
    df_color_name = [(int(i.split(", ")[0].replace("(","")),
                          int(i.split(", ")[1]),
                          int(i.split(", ")[2].replace(")",""))) for i in df_rgb]
    
    df_color_name = [closest_colour(i) for i in df_color_name]
    
    df = pd.DataFrame(zip(df_color_up, df_percent, df_color_name, df_rgb), columns = ['c_code','occurrence','color_name','color_rgb'])
    return df

def get_graph(df_input):
        list_color = list(df_input['color_name'])
        list_precent = [int(i) for i in list(df_input['occurrence'])]
        text_c = [c + ' ' + str(round(p*100/sum(list_precent),1)) +'%' for c, p in zip(list_color, list_precent)]
        fig, ax = plt.subplots(figsize=(90,90),dpi=10)
        wedges, text = ax.pie(list_precent,
                                labels= text_c,
                                labeldistance= 1.05,
                                colors = list_color,
                                textprops={'fontsize': 120, 'color':'black'}
                                )
        plt.setp(wedges, width=0.3)
        #create space in the center
        plt.setp(wedges, width=0.36)
        ax.set_aspect("equal")
        fig.set_facecolor('white')
        buf = BytesIO()
        fig.savefig(buf, format='jpg')
        buf.seek(0)
        data = base64.b64encode(buf.getvalue())
        data = data.decode()
        graph = 'data:image/jpg;base64,{}'.format(data)
        buf.close()
        return graph
        

@app.route('/', methods=['GET','POST'])
def home():
    if request.method == 'POST':
        get_img = request.files['image']
        top_colors = extcolors.extract_from_path(get_img, tolerance = 11, limit = 11)
        df_colors = color_to_df(top_colors)
        graph = get_graph(df_colors)
        colors = df_colors.to_dict(orient='records')
        data = get_img.getvalue()
        data = base64.b64encode(data)
        data = data.decode()
        img = 'data:image/jpg;base64,{}'.format(data)
        return render_template("index.html", img=img, graph = graph, colors=colors)
    return render_template("index.html", img = None, graph = None, colors=[])

if __name__ == "__main__":
    app.run(debug=True, port=5002)