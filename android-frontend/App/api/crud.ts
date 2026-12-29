import api from '@/App/api/config';

type Headers = Record<string, string>;

export const crudApi = (resource: string) => {
  const buildUrl = (id?: string | number) => (id ? `/${resource}/${id}/` : `/${resource}/`);

  return {
    getAll: <T>(params?: object, headers?: Headers) => api.get<T, T>(buildUrl(), { params, headers }),
    getById: <T>(id: string | number, headers?: Headers) => api.get<T, T>(buildUrl(id), { headers }),
    create: <T>(data: unknown, headers?: Headers) => api.post<T, T>(buildUrl(), data, { headers }),
    update: <T>(id: string | number, data: unknown, headers?: Headers) => api.put<T, T>(buildUrl(id), data, { headers }),
    patch: <T>(id: string | number, data: unknown, headers?: Headers) => api.patch<T, T>(buildUrl(id), data, { headers }),
    remove: (id: string | number, headers?: Headers) => api.delete<void, void>(buildUrl(id), { headers }),
  };
};