pipeline 
{
    agent 
    {
        docker { image 'ium-trainer:1.0' }
    }
    stages
    {
        stage('Checkout') 
        {
            steps { checkout scm }
        }
        stage('Build') 
        {
            steps { sh 'uv pip install --system -r requirements.txt'}
        }
        stage('Lint') 
        {
            steps 
            {
                sh 'uv run ruff format --check .'
                sh 'uv run ruff check .'
            }
        }   
        stage('Test') 
        {
            steps 
            {
                sh 'uv run pytest'
            }
        }
        stage('Run') {
            steps
            {
                sh 'uv run python -m src.train'
            }
        }
    }
    post 
    {
        success 
        {
            archiveArtifacts artifacts: 'models/logistic_regression_model.pkl'
        }
    }
}