import axios, { isAxiosError, type InternalAxiosRequestConfig } from 'axios';
import { useUserStore, type Tokens } from '@/App/store/auth';

type RetryableConfig = InternalAxiosRequestConfig & { hasRetried?: boolean };

const baseURL = process.env.EXPO_PUBLIC_API_URL;
const api = axios.create({ baseURL, timeout: 30000 });
let pendingRefresh: Promise<string> | null = null;

const requestNewTokens = async () => {
  const { refreshToken, login, logout } = useUserStore.getState();
  try {
    const { data } = await axios.post<Tokens>(`${baseURL}/auth/refresh/`, { refresh: refreshToken }, { timeout: 30000 });
    login(data);
    return data.access;
  } catch (error) {
    if (isAxiosError(error) && error.response?.status === 401) logout();
    throw error;
  }
};

api.interceptors.request.use((config) => {
  const { accessToken } = useUserStore.getState();
  if (accessToken && !config.url?.includes('auth/login')) {
    config.headers.Authorization = `Bearer ${accessToken}`;
  }
  return config;
});

api.interceptors.response.use(
  (response) => response.data,
  async (error) => {
    const config: RetryableConfig | undefined = error.config;
    const canRefresh =
      error.response?.status === 401 &&
      config &&
      !config.hasRetried &&
      !config.url?.includes('auth/login') &&
      useUserStore.getState().refreshToken;

    if (!canRefresh) return Promise.reject(error);

    config.hasRetried = true;
    pendingRefresh ??= requestNewTokens().finally(() => {
      pendingRefresh = null;
    });
    await pendingRefresh;
    return api(config);
  }
);

export default api;