import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()



# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
df = pd.read_csv('fcc-forum-pageviews.csv',index_col='date', parse_dates=True)
print(df.head())

# Clean data
#filtering out days when the page views were in the top 2.5% 
# of the dataset or bottom 2.5% of the dataset.

#lower bound=2.5 | upper bound=97.5 percentile
lower_bound=df['value'].quantile(0.025)
upper_bound=df['value'].quantile(0.975)

df = df[(df['value']>=lower_bound) & (df['value']<=upper_bound)]
print(df.head())
print(df.info())


#produce the time series trend graph
def draw_line_plot():
    # Draw line plot
    #copy of df
    df_line=df.copy()

    fig,ax=plt.subplots(figsize=(15,5))# fig --full figure, ax-- plotting area
    ax.plot(df_line.index, df_line['value'],color='red', linewidth=1)
    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")

    # Save image and return fig (don't change this part)
    fig.savefig('line_plot.png')
    plt.show()
    return fig

def draw_bar_plot():
    # Copy and modify data for monthly bar plot
    df_bar = df.copy()

    # Draw bar plot
    #We need average daily page views for each month, grouped by year.

    #add year and month columns
    df_bar['year']=df_bar.index.year
    df_bar['month']=df_bar.index.month
    
    #group by year and month and calculate mean:
    df_grouped=df_bar.groupby(['year', 'month'])['value'].mean().unstack()
    #.unstack() -- converts months into columns, which is needed for Matplotlib’s stacked/side-by-side bar plot
    
    # Replace the numeric month labels with month names
    month_names = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
    df_grouped.columns = month_names
    
    fig, ax = plt.subplots(figsize=(15,7))
    df_grouped.plot(kind='bar', ax=ax)

    plt.xlabel("Years")
    plt.ylabel("Average Page Views")

    plt.legend(title="Months")


    # Save image and return fig (don't change this part)
    fig.savefig('bar_plot.png')
    plt.show()
    return fig
draw_bar_plot()

def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    # Draw box plots (using Seaborn)
    df_year=df_box.copy()
    df_month=df_box.copy()

    fig, ax=plt.subplots(1,2, figsize=(15,7))

    #year-wise plot
    sns.boxplot(x='year', y='value',data=df_year, ax=ax[0])
    ax[0].set_title('Year-wise Box Plot (Trend)')
    ax[0].set_xlabel('Year')
    ax[0].set_ylabel('Page Views')

  # Month-wise box plot (Seasonality) with proper order
    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    sns.boxplot(x='month', y='value', data=df_month, order=month_order, ax=ax[1])
    ax[1].set_title('Month-wise Box Plot (Seasonality)')
    ax[1].set_xlabel('Month')
    ax[1].set_ylabel('Page Views')

    # Adjust layout to prevent overlap
    plt.tight_layout()

    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    plt.show()
    return fig
draw_box_plot()