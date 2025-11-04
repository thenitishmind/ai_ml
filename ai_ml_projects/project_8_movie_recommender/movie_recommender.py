"""
Movie Recommendation System
Developed by: Nitish
Description: Recommends movies using collaborative and content-based filtering
"""

import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.sparse import csr_matrix
import warnings
warnings.filterwarnings('ignore')

class MovieRecommender:
    """Movie Recommendation System"""
    
    def __init__(self):
        self.user_movie_matrix = None
        self.movie_features = None
        self.movie_tfidf = None
        self.vectorizer = TfidfVectorizer(stop_words='english')
        
    def generate_sample_data(self, n_users=100, n_movies=50):
        """Generate sample movie rating data"""
        np.random.seed(42)
        
        # Generate movie titles
        genres = ['Action', 'Comedy', 'Drama', 'Horror', 'Sci-Fi', 'Romance', 'Thriller']
        movie_titles = [
            f"{genre} Movie {i+1}" for genre in genres 
            for i in range(n_movies // len(genres))
        ][:n_movies]
        
        # Generate user-movie ratings matrix
        ratings = []
        user_ids = []
        movie_ids = []
        
        for user_id in range(n_users):
            # Each user rates random subset of movies
            n_ratings = np.random.randint(10, 30)
            rated_movies = np.random.choice(n_movies, n_ratings, replace=False)
            
            for movie_id in rated_movies:
                # Ratings tend to be positive (simulating real behavior)
                rating = np.random.choice([1, 2, 3, 4, 5], p=[0.1, 0.1, 0.2, 0.3, 0.3])
                ratings.append(rating)
                user_ids.append(user_id)
                movie_ids.append(movie_id)
        
        # Create DataFrames
        ratings_df = pd.DataFrame({
            'user_id': user_ids,
            'movie_id': movie_ids,
            'rating': ratings
        })
        
        movies_df = pd.DataFrame({
            'movie_id': range(n_movies),
            'title': movie_titles,
            'genre': [title.split()[0] for title in movie_titles],
            'description': [f"An exciting {title.lower()} film with great plot and acting." 
                          for title in movie_titles]
        })
        
        # Create user-movie matrix
        user_movie_matrix = ratings_df.pivot_table(
            index='user_id', 
            columns='movie_id', 
            values='rating'
        ).fillna(0)
        
        return ratings_df, movies_df, user_movie_matrix
    
    def prepare_content_features(self, movies_df):
        """Prepare content-based features"""
        # Combine title and description for TF-IDF
        content = movies_df['title'] + ' ' + movies_df['description']
        self.movie_tfidf = self.vectorizer.fit_transform(content)
        self.movie_features = movies_df
    
    def collaborative_filtering(self, user_id, user_movie_matrix, n_recommendations=5):
        """User-based collaborative filtering"""
        if user_id not in user_movie_matrix.index:
            return []
        
        # Get user ratings
        user_ratings = user_movie_matrix.loc[user_id].values.reshape(1, -1)
        other_users = user_movie_matrix.drop(user_id)
        
        # Calculate cosine similarity with other users
        similarities = cosine_similarity(user_ratings, other_users.values)[0]
        
        # Get top similar users
        similar_users_idx = np.argsort(similarities)[::-1][:10]
        similar_users = other_users.iloc[similar_users_idx]
        
        # Recommend movies that similar users liked but current user hasn't rated
        user_watched = set(np.where(user_movie_matrix.loc[user_id] > 0)[0])
        
        recommendations = {}
        for similar_user in similar_users.index:
            similar_user_movies = set(np.where(user_movie_matrix.loc[similar_user] > 0)[0])
            new_movies = similar_user_movies - user_watched
            
            for movie_id in new_movies:
                if movie_id not in recommendations:
                    recommendations[movie_id] = 0
                recommendations[movie_id] += user_movie_matrix.loc[similar_user, movie_id]
        
        # Sort by score and return top N
        sorted_recommendations = sorted(recommendations.items(), 
                                       key=lambda x: x[1], 
                                       reverse=True)[:n_recommendations]
        
        return [movie_id for movie_id, score in sorted_recommendations]
    
    def content_based_filtering(self, movie_id, n_recommendations=5):
        """Content-based filtering using movie features"""
        if self.movie_tfidf is None:
            return []
        
        # Get movie vector
        movie_vector = self.movie_tfidf[movie_id:movie_id+1]
        
        # Calculate similarity with all movies
        similarities = cosine_similarity(movie_vector, self.movie_tfidf)[0]
        
        # Get top similar movies (excluding the movie itself)
        similar_movies_idx = np.argsort(similarities)[::-1][1:n_recommendations+1]
        
        return similar_movies_idx.tolist()
    
    def hybrid_recommendation(self, user_id, user_movie_matrix, n_recommendations=5):
        """Hybrid recommendation combining collaborative and content-based"""
        # Get collaborative recommendations
        collab_recs = self.collaborative_filtering(user_id, user_movie_matrix, n_recommendations*2)
        
        # Get user's favorite movies
        user_ratings = user_movie_matrix.loc[user_id]
        favorite_movies = user_ratings[user_ratings > 3].index.tolist()[:3]
        
        # Get content-based recommendations from favorites
        content_recs = []
        for fav_movie in favorite_movies:
            content_recs.extend(self.content_based_filtering(fav_movie, n_recommendations//2))
        
        # Combine and deduplicate
        all_recs = list(set(collab_recs + content_recs))
        
        return all_recs[:n_recommendations]
    
    def get_popular_movies(self, ratings_df, n_recommendations=5):
        """Get most popular movies by average rating"""
        movie_ratings = ratings_df.groupby('movie_id')['rating'].agg(['mean', 'count'])
        movie_ratings = movie_ratings[movie_ratings['count'] >= 5]  # At least 5 ratings
        popular_movies = movie_ratings.sort_values('mean', ascending=False).head(n_recommendations)
        return popular_movies.index.tolist()

def main():
    """Main function to run the movie recommender"""
    print("🎬 Movie Recommendation System")
    print("Developed by: Nitish\n")
    
    # Initialize recommender
    recommender = MovieRecommender()
    
    # Generate sample data
    print("📊 Generating sample movie rating data...")
    ratings_df, movies_df, user_movie_matrix = recommender.generate_sample_data(
        n_users=100, n_movies=50
    )
    print(f"✅ Generated data for {len(user_movie_matrix)} users and {len(movies_df)} movies")
    print(f"   Total ratings: {len(ratings_df)}")
    
    # Prepare content features
    print("\n🔧 Preparing content-based features...")
    recommender.prepare_content_features(movies_df)
    print("✅ Features prepared")
    
    # Display sample data
    print("\n📋 Sample Movies:")
    print(movies_df.head(10))
    
    print(f"\n📊 Rating Statistics:")
    print(ratings_df['rating'].describe())
    
    # Test recommendations for sample users
    print("\n" + "="*70)
    print("RECOMMENDATION EXAMPLES")
    print("="*70)
    
    test_users = [0, 5, 10]
    
    for user_id in test_users:
        if user_id not in user_movie_matrix.index:
            continue
        
        print(f"\n👤 User {user_id} Recommendations:")
        
        # User's current ratings
        user_ratings = user_movie_matrix.loc[user_id]
        watched_movies = user_ratings[user_ratings > 0].head(5)
        
        print(f"   Currently Watching:")
        for movie_id, rating in watched_movies.items():
            movie_title = movies_df.loc[movie_id, 'title']
            print(f"      • {movie_title} (Rating: {int(rating)}/5)")
        
        # Collaborative filtering recommendations
        collab_recs = recommender.collaborative_filtering(user_id, user_movie_matrix, 5)
        print(f"\n   🎯 Collaborative Filtering Recommendations:")
        for i, movie_id in enumerate(collab_recs[:5], 1):
            movie_title = movies_df.loc[movie_id, 'title']
            print(f"      {i}. {movie_title}")
        
        # Content-based recommendations (if user has watched movies)
        if len(watched_movies) > 0:
            favorite_movie_id = watched_movies.idxmax()
            content_recs = recommender.content_based_filtering(favorite_movie_id, 3)
            print(f"\n   📝 Content-Based Recommendations (similar to '{movies_df.loc[favorite_movie_id, 'title']}'):")
            for i, movie_id in enumerate(content_recs[:3], 1):
                movie_title = movies_df.loc[movie_id, 'title']
                print(f"      {i}. {movie_title}")
        
        # Hybrid recommendations
        hybrid_recs = recommender.hybrid_recommendation(user_id, user_movie_matrix, 5)
        print(f"\n   🔄 Hybrid Recommendations:")
        for i, movie_id in enumerate(hybrid_recs[:5], 1):
            movie_title = movies_df.loc[movie_id, 'title']
            print(f"      {i}. {movie_title}")
    
    # Popular movies
    print("\n" + "="*70)
    print("POPULAR MOVIES")
    print("="*70)
    popular_movies = recommender.get_popular_movies(ratings_df, 10)
    print("\n🏆 Top 10 Popular Movies:")
    for i, movie_id in enumerate(popular_movies, 1):
        movie_title = movies_df.loc[movie_id, 'title']
        avg_rating = ratings_df[ratings_df['movie_id'] == movie_id]['rating'].mean()
        print(f"   {i}. {movie_title} (Avg Rating: {avg_rating:.2f}/5)")
    
    print("\n" + "="*70)
    print("✅ Movie Recommendation System Demo Completed!")
    print("="*70)

if __name__ == "__main__":
    main()

