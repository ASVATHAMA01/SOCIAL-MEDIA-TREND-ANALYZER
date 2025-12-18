#!/usr/bin/env python3
"""
Social Media Trend Analyzer - Sample Dataset Generator
Generates realistic trending data for testing
"""

import csv
import random
from datetime import datetime, timedelta

# Configuration
ROWS = 200
OUTPUT_FILE = 'sample_dataset.csv'

# Data pools
PLATFORMS = [
    'TikTok', 'YouTube', 'Instagram', 'Twitter', 'Snapchat',
    'Reddit', 'Pinterest', 'LinkedIn', 'Twitch', 'BeReal'
]

CONTENT_TYPES = [
    'Dancing', 'Gaming', 'Challenge', 'Travel', 'Vlog',
    'Anime', 'Songs', 'Fun', 'Sports', 'Fashion',
    'Food', 'Technology', 'Music', 'Fitness'
]

SONG_NAMES = [
    'Blinding Lights', 'Shape of You', 'Levitating', 'Anti-Hero',
    'As It Was', 'Ophelia', 'Sunset Dreams', 'Electric Soul',
    'Move It', 'Power Play', 'Game On', 'Musical Journey',
    'Groove Moves', 'Anime Love', 'Song Vibes', 'Daily Life',
    'Life Hacks', 'New Horizons', 'Dream Big', 'Feel The Beat'
]

ARTISTS = [
    'The Weeknd', 'Ed Sheeran', 'Dua Lipa', 'Taylor Swift',
    'Harry Styles', 'The Lumineers', 'Luna Nova', 'Neon Lights',
    'Dance Kings', 'Game Legends', 'Vlog Stars', 'Sound Creators',
    'Sports Fans', 'Food Lovers', 'Tech News', 'Fashion Icons',
    'Gaming Masters', 'Travelers', 'Music Lovers', 'Life Coaches'
]

HASHTAGS = {
    'Dancing': ['#TikTokDance', '#DanceChallenge', '#Trending', '#FYP', '#ForYou'],
    'Gaming': ['#Gaming', '#GamingSetup', '#Twitch', '#GameOn', '#Esports'],
    'Challenge': ['#Challenge', '#TikTokChallenge', '#Viral', '#Trending', '#Challenge2025'],
    'Travel': ['#Travel', '#Adventure', '#Wanderlust', '#Explore', '#TravelBlog'],
    'Vlog': ['#Vlog', '#VlogLife', '#DailyVlog', '#Lifestyle', '#VloggingCommunity'],
    'Anime': ['#Anime', '#AnimeLovers', '#Manga', '#Otaku', '#AnimeFan'],
    'Songs': ['#Music', '#NewMusic', '#SoundTrack', '#MusicProduction', '#IndieMusic'],
    'Fun': ['#Fun', '#FunnyVideos', '#Hilarious', '#Comedy', '#Entertaining'],
    'Sports': ['#Sports', '#Football', '#Basketball', '#Fitness', '#Athletic'],
    'Fashion': ['#Fashion', '#Style', '#OOTD', '#FashionTrends', '#Fashionista'],
    'Food': ['#Food', '#FoodBlog', '#Cooking', '#Recipe', '#Foodie'],
    'Technology': ['#Tech', '#Technology', '#Innovation', '#Gadgets', '#TechNews'],
    'Music': ['#Music', '#LiveMusic', '#Concert', '#Artist', '#Musician'],
    'Fitness': ['#Fitness', '#Workout', '#GymLife', '#HealthyLifestyle', '#FitnessCommunity']
}

REGIONS = ['USA', 'Europe', 'Asia', 'India', 'Global', 'UK', 'Canada', 'Australia']

def generate_dataset(rows):
    """Generate sample dataset"""
    data = []
    start_date = datetime(2025, 1, 1)
    
    for i in range(rows):
        content_type = random.choice(CONTENT_TYPES)
        
        row = {
            'platform': random.choice(PLATFORMS),
            'content_type': content_type,
            'song_name': random.choice(SONG_NAMES),
            'artist': random.choice(ARTISTS),
            'hashtag': random.choice(HASHTAGS[content_type]),
            'usage_count': random.randint(1000, 5000),
            'date': (start_date + timedelta(days=i % 30)).strftime('%Y-%m-%d'),
            'engagement': random.randint(10000, 500000),
            'region': random.choice(REGIONS)
        }
        data.append(row)
    
    return data

def save_to_csv(data, filename):
    """Save dataset to CSV file"""
    if not data:
        print("No data to save!")
        return
    
    fieldnames = data[0].keys()
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    
    print(f"✅ Dataset saved to {filename}")
    print(f"📊 Total rows: {len(data)}")
    print(f"📁 File size: {len(open(filename).read())} bytes")

def main():
    """Main function"""
    print("🚀 Social Media Trend Analyzer - Dataset Generator")
    print("=" * 50)
    print(f"📊 Generating {ROWS} sample rows...")
    
    data = generate_dataset(ROWS)
    save_to_csv(data, OUTPUT_FILE)
    
    print("\n📝 Sample Data (first 3 rows):")
    print("-" * 50)
    for i, row in enumerate(data[:3]):
        print(f"\nRow {i+1}:")
        for key, value in row.items():
            print(f"  {key}: {value}")
    
    print("\n✨ Dataset generated successfully!")
    print(f"📌 Platforms: {len(set(row['platform'] for row in data))}")
    print(f"📌 Content Types: {len(set(row['content_type'] for row in data))}")
    print(f"📌 Regions: {len(set(row['region'] for row in data))}")

if __name__ == '__main__':
    main()
