import pandas as pd 

import plotly.express as px
df=pd.read_csv("flood_data.csv")
from dash import Dash, html, dcc, Input, Output
from dash.dash_table import DataTable

app = Dash("Nepal Flood Emergency Response Dashboard")
# filter by risk lvl
# critical= df[df["RiskLevel"]=="Critical"]


#byt age
#elderly = df[df["Age"] > 70]

#multiple conditions 
#high_risk = df[
 #   (df["RiskLevel"] == "Critical") &
  #  (df["MobilityAssistance"] == "Yes")
#]


   
basedf = df[["FullName","Phone","CurrentStatus","CurrentLocation","Lat","Lng","LastContact"]]



#sort
#df.sort_values("WaterDepth_cm", ascending=False)



#priortiy score 
#df["PriorityScore"] = (
 #   df["WaterDepth_cm"] * 0.5
#)


total = len(df)

critical = len(df[df["RiskLevel"] == "Critical"])
high = len(df[df["RiskLevel"] == "High"])
moderate = len(df[df["RiskLevel"] == "Moderate"])
low = len(df[df["RiskLevel"] == "Low"])
card_style = {
    "padding": "10px",
    "backgroundColor": "#f5f5f5",
    "borderRadius": "8px",
    "textAlign": "center",
    "flex": "1"
}


df["RiskLevel"] = df["RiskLevel"].str.strip().str.title()

#basic plotly chart


# fig = px.histogram(df, x="RiskLevel")
# fig.show()


# hover_data=["Phone","WaterDepth_cm"]


color_map = {
    "Critical": "crimson",
    "High": "darkorange",
    "Moderate": "yellow",
    "Low": "darkgreen"
}

fig = px.scatter_map(
    df,
    lat="Lat",
    lon="Lng",
    color="RiskLevel",
    color_discrete_map=color_map,
    zoom=4,
    hover_name="FullName",
    hover_data=[
        "Phone",
        "CurrentStatus",
        "CurrentLocation",
        "LastContact",
        "EmergencyContact",
        "Notes"
    ],
)

fig.update_layout(
    mapbox_style="open-street-map",
    hoverlabel=dict(
        font_size=9   
    )
)
fig.update_layout(mapbox_style="open-street-map")
#fig.show()


app.layout = html.Div([


    html.Div([

        
        html.Div([
            dcc.Graph(id="map", figure=fig, style={"height": "100%"})
        ], style={
            "flex": "9",
            "minWidth": "0"
        }),

       
        html.Div([
            html.Div([
                html.Div([
                    html.Div("Total People"),
                    html.H2(total)
                ], style=card_style),

                html.Div([
                    html.Div("Critical Risk"),
                    html.H2(critical)
                ], style=card_style),

                html.Div([
                    html.Div("High Risk"),
                    html.H2(high)
                ], style=card_style),

                html.Div([
                    html.Div("Moderate Risk"),
                    html.H2(moderate)
                ], style=card_style),

                html.Div([
                    html.Div("Low Risk"),
                    html.H2(low)
                ], style=card_style),

            ], style={
                "display": "flex",
                "gap": "10px",
                "justifyContent": "center"
            })
        ], style={
            "flex": "10",
            "padding": "8px",
            "display": "flex",
            "flexDirection": "column",
            "justifyContent": "center"
        })

    ], style={
    
    "display": "flex",
    "height": "45vh"
 }),

    html.Div([

    
    html.Div([
        html.H3("Search and Filter"),
        dcc.Input(
            id = "All-search",
            type ="text",
            placeholder="Search All Records",
            style={
                "width":"100%",
                "padding":"10px",
                "marginBottom":"15px"
            }
        ),
        dcc.Dropdown(
            id = "risk-filter",
            options =[ 
                {"label":r,"value":r}for r in sorted(df["RiskLevel"].dropna().unique())
            ],
            placeholder="Filter by Risk Level",
            multi=True,
            style = {"marginBottom":"10px"}
        ),

        dcc.Dropdown(
            id = "lang-filter",
            options =[ 
                {"label":r,"value":r}for r in sorted(df["PrimaryLanguage"].dropna().unique())
            ],
            placeholder="Filter by Primary Language",
            multi=True,
            style = {"marginBottom":"10px"}
        ),
        dcc.Dropdown(
            id = "status-filter",
            options =[ 
                {"label":r,"value":r}for r in sorted(df["CurrentStatus"].dropna().unique())
            ],
            placeholder="Filter by Current Status",
            multi=True,
            style = {"marginBottom":"10px"}
        ),
    ], style = {
        "flex":"1",
        "minWidth":"250px",
        "padding":"15px",
        "backgroundColor":"#f7f7f7",
        "borderRight":"1px solid #ddd",
        "display":"flex",
        "flexDirection":"column",
        "gap":"10px"




    }),
    
        













  
    html.Div([
        DataTable(
            id="records-table",
            style_as_list_view=True,

            data=df.to_dict("records"),

            columns=[{"name": c, "id": c} for c in basedf.columns],

            virtualization=True,
            page_action= "none",
            style_data_conditional=[
                {
                    "if": {"filter_query": "{RiskLevel} = 'Critical'"},
                    "backgroundColor": "#ff3030"
                },
                {
                    "if": {"filter_query": "{RiskLevel} = 'High'"},
                    "backgroundColor": "#ee8e35"
                },
                {
                    "if": {"filter_query": "{RiskLevel} = 'Moderate'"},
                    "backgroundColor": "#ecec90"
                },
                {
                    "if": {"filter_query": "{RiskLevel} = 'Low'"},
                    "backgroundColor": "#bdf5bd"
                }
            ],
            
        

            style_table={


    "height": "600px",

    "overflowY": "scroll",
    "overflowX": "scroll",
    "minWidth": "100%",
    "border":"1px solid black"
},
    style_cell={
    "textAlign": "left",
    "padding": "16px 14px",
    "minWidth": "180px",
    "width": "180px",
    "maxWidth": "250px",
    "whiteSpace": "normal"
    },
    style_header={
    "backgroundColor": "#eaeaea",
    "border":"none",
    "borderBottom":"1px solid black",

    "fontSize": "14px",
    "fontWeight": "600",
    "textTransform": "uppercase",
    "letterSpacing": "0.05em",

    "padding": "14px"
    
    }

        )
    ], style={
    "flex": "4",
    "padding": "10px",
    "overflow": "hidden"
})

], style={
    "display": "flex",
    "height": "55vh"
})
] ,
 )



@app.callback(
    Output("records-table", "data"),
    Input("All-search", "value"),
    Input("risk-filter", "value"),
    Input("lang-filter", "value"),
    Input("status-filter", "value")
)

def update_table(search, risk_levels, languages, statuses):
    filtered_df= df.copy()

    if search:
        search = search.lower()
        filtered_df=filtered_df[
            filtered_df.astype(str).apply(lambda row:
                                          row.str.lower().str.contains(search, regex=False, na=False)
            ).any(axis=1)
        ]
    
    if risk_levels:
        filtered_df=filtered_df[filtered_df["RiskLevel"].isin(risk_levels)]


    if languages:
        filtered_df=filtered_df[filtered_df["PrimaryLanguage"].isin(languages)]


    if statuses:
        filtered_df=filtered_df[filtered_df["CurrentStatus"].isin(statuses)]

    return filtered_df[df.columns].to_dict("records")















































if __name__ == "__main__":
    app.run(debug=True)
