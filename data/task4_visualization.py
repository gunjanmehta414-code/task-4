import pandas as pd
import matplotlib.pyplot as plt
import os

#creating folder
output_folder = 'outputs'
if not os.path.exists(output_folder):
    os.makedirs(output_folder)
    print(f"Directory '{output_folder}' created successfully!")   
#loading 
file_path = 'data/trends_analysed.csv'
if not os.path.exists(file_path):
    print(f"Error: {file_path} not found. Please run Task 3 first!")
else:
    df = pd.read_csv(file_path)
    print(f"Successfully loaded {len(df)} rows for visualization.")
#top 10 stories by score
    print("\nCreating Chart 1: Top 10 Stories...")
    top_10 = df.nlargest(10, 'score').copy()
#shorten stories
    top_10['short_title'] = top_10['title'].apply(lambda x: x[:47] + '...' if len(x) > 50 else x)
#create horizontal bar chart
    plt.figure(figsize=(10, 6))
    plt.barh(top_10['short_title'], top_10['score'], color='skyblue', edgecolor='black')
#add labels and title
    plt.title('Top 10 Highest Scoring Stories on TrendPulse', fontsize=14, fontweight='bold')
    plt.xlabel('Score (Upvotes)', fontsize=12)
    plt.ylabel('Story Title', fontsize=12)
    plt.gca().invert_yaxis()
    chart1_path = os.path.join(output_folder, 'chart1_top_stories.png')
    plt.savefig(chart1_path, bbox_inches='tight')
    print(f"Chart 1 saved to {chart1_path}")
#show the plot
    plt.show()

    print("\nCreating Chart 2: Category Distribution...")

#count the number of stories in each category
    category_counts = df['category'].value_counts()

#using hex codes for colors
    colors = ['#3498db', '#e67e22', '#2ecc71', '#e74c3c', '#9b59b6']
#ceate bar chart
    plt.figure(figsize=(10, 6))
    category_counts.plot(kind='bar', color=colors, edgecolor='black')
#add labels and title
    plt.title('Number of Stories by Category', fontsize=14, fontweight='bold')
    plt.xlabel('Category Name', fontsize=12)
    plt.ylabel('Number of Stories', fontsize=12)
#rotate x-axis labels for better readability
    plt.xticks(rotation=45)

    chart2_path = os.path.join(output_folder, 'chart2_categories.png')
    plt.savefig(chart2_path, bbox_inches='tight')
    print(f"Chart 2 saved to {chart2_path}")
    plt.show()

    print("\nCreating Chart 3: Score vs Comments Scatter Plot...")

    plt.figure(figsize=(10, 6))
    
#separate popular and non-popular stories based on the 'is_popular' column
    popular = df[df['is_popular'] == True]
    not_popular = df[df['is_popular'] == False]

#plot non-popular stories in gray and popular stories in gold with black edges
    plt.scatter(not_popular['score'], not_popular['num_comments'], 
                alpha=0.5, c='gray', label='Below Average Score')
    plt.scatter(popular['score'], popular['num_comments'], 
                alpha=0.7, c='gold', edgecolors='black', s=80, label='Popular (Above Average)')

#add labels and title
    plt.title('Correlation: Score vs. Number of Comments', fontsize=14, fontweight='bold')
    plt.xlabel('Score (Upvotes)', fontsize=12)
    plt.ylabel('Number of Comments', fontsize=12)
    plt.legend()

#save
    chart3_path = os.path.join(output_folder, 'chart3_scatter.png')
    plt.savefig(chart3_path, bbox_inches='tight')
    print(f"Chart 3 saved to {chart3_path}")
    plt.show()

#bonus
    print("\nCreating Final Dashboard...")

#create grid
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(20, 7))
    fig.suptitle('TrendPulse Data Insights Dashboard', fontsize=22, fontweight='bold', y=1.05)

    ax1.barh(top_10['short_title'], top_10['score'], color='skyblue')
    ax1.set_title('Top 10 Stories by Score')
    ax1.invert_yaxis()

    ax2.bar(category_counts.index, category_counts.values, color=colors)
    ax2.set_title('Stories per Category')
    ax2.tick_params(axis='x', rotation=45)

    ax3.scatter(df['score'], df['num_comments'], c=df['is_popular'].map({True: 'gold', False: 'gray'}), alpha=0.6)
    ax3.set_title('Score vs. Comments Correlation')
    ax3.set_xlabel('Score')
    ax3.set_ylabel('Comments')

#save the dashboard
    plt.tight_layout()
    dashboard_path = os.path.join(output_folder, 'dashboard.png')
    plt.savefig(dashboard_path, bbox_inches='tight')
    print(f"FINAL BONUS: Dashboard saved to {dashboard_path}")
    
    plt.show()