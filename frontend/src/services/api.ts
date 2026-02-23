import axios from "axios";

const API_BASE_URL = import.meta.env.VITE_BACKEND_URL; 

console.log("Backend URL:", API_BASE_URL);
// Change to deployed backend later

export interface ChatResponse {
  response: string;
}

export const sendMessage = async (message: string): Promise<ChatResponse> => {
  const response = await axios.post<ChatResponse>(
    `${API_BASE_URL}/chat`,
    { message }
  );

  return response.data;
};

export const uploadResume = async (resumeText: string) => {
  return axios.post(`${API_BASE_URL}/upload-resume`, {
    resume_text: resumeText,
  });
};