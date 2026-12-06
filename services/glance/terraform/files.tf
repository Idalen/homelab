resource "local_file" "ansible_inventory" {
  filename = "${path.module}/../../../shared/inventory/glance.yml"

  content = yamlencode({
    all = {
      children = {
        glance = {
          hosts = {
            glance-lxc = {
              ansible_host = module.lxc.ip_address
              ansible_user = "root"
            }
          }
        }
      }
    }
  })
}
