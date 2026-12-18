pipeline 
{
    agent 
    {
        label 'ium-agent'
    }
    stages-tra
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
    }
    post 
    {
        success 
        {
            archiveArtifacts artifacts: 'model.pkl'
        }
    }
}