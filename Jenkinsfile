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
                sh 'uv run -m pytest'
            }
        }
        stage('Run') {
            steps
            {
                sh 'uv run python src/train.py'
            }
        }
    }
    post 
    {
        success 
        {
            archiveArtifacts artifacts: 'model.pkl'
        }
    }
}